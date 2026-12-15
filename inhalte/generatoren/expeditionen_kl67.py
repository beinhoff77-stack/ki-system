#!/usr/bin/env python3
"""Expeditionen Klasse 6 (6-pizzaabend … 6-klassenumfrage) und Klasse 7 (7-seerosenteich, 7-fliesenornament, 7-taxi_leihrad, 7-sportfest, 7-treffpunkt).
Aufruf: python3 -I inhalte/generatoren/expeditionen_kl67.py → schreibt inhalte/expeditionen/<schluessel>.json
Lösungen rechnet das Programm (Fraction, exakt, mit demselben Rechner wie tools/inhalt_pruefen.py); jeder Teil nennt die Werte, die er braucht."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction  # noqa: E402
import _exp8  # noqa: E402
from _exp8 import WURZEL, B, auswahl  # noqa: E402


def _fr(v): return Fraction(str(v)) if isinstance(v, float) else v


def zahl(k, text, wert, *a, **kw): return _exp8.zahl(k, text, _fr(wert), *a, **kw)


def luecken(k, text, schablone, hinweis, werte, *a, **kw): return _exp8.luecken(k, text, schablone, hinweis, [_fr(v) for v in werte], *a, **kw)


def schreibe(klasse, schluessel, titel, einleitung, vor, teile):
    exp = {'schluessel': schluessel, 'klasse': {'gym_by': klasse}, 'titel': titel, 'autor': 'Claude (Auftrag Expeditionen Klasse 6 und 7)',
           'einleitung': einleitung, 'voraussetzungen': vor, 'teile': teile}
    ziel = WURZEL / 'inhalte' / 'expeditionen' / f'{schluessel}.json'
    ziel.write_text(json.dumps(exp, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'geschrieben: {ziel.name} ({len(teile)} Teile)')


# ============================================================ 6-pizzaabend
BR, PR, TB = 'bruch.brueche', 'groessen.proportional', 'zahlen.teilbarkeit'
BT, VG, DS, VF = B(BR, 'bruchteil_von'), B(BR, 'vergleichen'), B(PR, 'dreisatz'), B(TB, 'vielfache')
schreibe(6, '6-pizzaabend', 'Pizzaabend',
 'Deine Klasse feiert einen Pizzaabend. Bestellt sind drei Pizzen mit je 8 Stücken, also 24 Stücke. Du teilst auf, vergleichst die Portionen der Gruppen, '
 'rechnest die Kosten aus und suchst das beste Angebot.', [BT, VG, DS, VF], [
 zahl('a', 'Die 3 Pizzen haben zusammen 24 Stücke. Gruppe A isst 3/8 aller Stücke. Wie viele Stücke isst Gruppe A?', 9, '24 / 8 * 3',
      'Gegeben: 24 Stücke, Anteil 3/8. Gesucht: 3/8 von 24. Ansatz: erst durch den Nenner teilen, dann mit dem Zähler malnehmen. Rechnung: 24 : 8 = 3; 3 · 3 = 9. Antwort: Gruppe A isst 9 Stücke.',
      'Ein Achtel von 24 bekommst du, wenn du 24 durch 8 teilst. Dann brauchst du drei solche Achtel.', BT, einheit='Stücke'),
 auswahl('b', 'Gruppe A isst 3/8 der 24 Stücke (Teil a), Gruppe B isst 5/12 und Gruppe C die übrigen 5/24. Ordne die Anteile von klein nach groß.',
      '5/24 < 3/8 < 5/12', ['3/8 < 5/24 < 5/12', '5/24 < 5/12 < 3/8'],
      'Gegeben: 3/8, 5/12, 5/24 (zusammen alle 24 Stücke). Gesucht: Anteile der Größe nach ordnen. Ansatz: auf den gemeinsamen Nenner 24 erweitern. Rechnung: 3/8 = 9/24; 5/12 = 10/24; 5/24 bleibt. Antwort: 5/24 < 9/24 < 10/24, also 5/24 < 3/8 < 5/12. '
      'Probe in Stücken: 5 < 9 < 10, und 5 + 9 + 10 = 24. Falsch: 3/8 < 5/24 < 5/12 vergleicht nur die Zähler (3 < 5 = 5) und erweitert nicht auf einen gemeinsamen Nenner; 5/24 < 5/12 < 3/8 vergleicht nur die Nenner und denkt „größerer Nenner = kleinerer Bruch“ (24 > 12 > 8), '
      'ohne die Zähler zu beachten.',
      'Bringe alle drei Brüche auf denselben Nenner, dann kannst du die Zähler vergleichen.', VG, pos=2),
 zahl('c', 'Die 24 Stücke kosten zusammen 36 €. Der Preis wird gerecht nach Stücken geteilt. Gruppe A hat 9 Stücke gegessen (Teil a). Wie viel muss Gruppe A bezahlen?', 13.5, '36 / 24 * 9',
      'Gegeben: 24 Stücke kosten 36 €, Gruppe A isst 9 Stücke. Gesucht: Preis für 9 Stücke. Ansatz: Dreisatz über ein Stück. Rechnung: 36 € : 24 = 1,50 € für 1 Stück; 1,50 € · 9 = 13,50 €. Antwort: Gruppe A zahlt 13,50 €.',
      'Rechne zuerst aus, was ein einziges Stück kostet.', DS, einheit='€'),
 zahl('d', 'Beim nächsten Fest gibt es auch Blechpizza: Eine Pizza hat 8 Stücke, ein Blech hat 12 Stücke. Welche kleinste positive Stückzahl kannst du entweder mit ganzen Pizzen oder mit ganzen Blechen bestellen?',
      24, '24',
      'Gegeben: Pizza 8 Stücke, Blech 12 Stücke. Gesucht: kleinste positive Stückzahl, die sich mit ganzen Pizzen und auch mit ganzen Blechen bestellen lässt (kleinstes gemeinsames Vielfaches). Ansatz: Vielfache aufschreiben. Rechnung: Vielfache von 8: 8, 16, 24, 32; Vielfache von 12: 12, 24, 36. '
      'Die erste Zahl in beiden Reihen ist 24. Antwort: Die kleinste Stückzahl ist 24 (3 Pizzen oder 2 Bleche).',
      'Schreibe die Vielfachen von 8 und die Vielfachen von 12 nebeneinander und suche die erste gemeinsame Zahl.', VF, einheit='Stücke'),
 auswahl('e', 'Zwei Angebote: Die Pizza hat 8 Stücke und kostet 12 €. Das Blech hat 12 Stücke (Teil d) und kostet 16,80 €. Welches Angebot kostet je Stück weniger?',
      'Das Blech kostet je Stück weniger: 1,40 € je Stück, bei der Pizza sind es 1,50 € je Stück',
      ['Die Pizza kostet je Stück weniger, weil 1,50 € je Stück die größere Zahl ist', 'Die Pizza kostet je Stück weniger, weil 12 € weniger ist als 16,80 €'],
      'Gegeben: Pizza 8 Stücke für 12 €, Blech 12 Stücke für 16,80 €. Gesucht: Preis je Stück vergleichen. Ansatz: Preis durch Stückzahl. Rechnung: 12 € : 8 = 1,50 €; 16,80 € : 12 = 1,40 €. '
      'Antwort: Das Blech kostet je Stück weniger. Falsch: „1,50 € je Stück ist die größere Zahl“ ist richtig gerechnet, aber falsch gedeutet (gefragt ist, was je Stück weniger kostet, also der kleinere Preis); '
      '„12 € ist weniger als 16,80 €“ vergleicht Gesamtpreise für verschiedene Mengen, nicht den Preis je Stück.',
      'Verschiedene Mengen vergleichst du fair über den Preis für ein Stück.', DS, pos=0)])

# ============================================================ 6-preisschilder
DZ, EH = 'bruch.dezimal', 'groessen.einheiten'
RU, DB, MA = B(DZ, 'runden'), B(DZ, 'dezimal_zu_bruch'), B(EH, 'masse')
schreibe(6, '6-preisschilder', 'Preisschilder',
 'Auf dem Wochenmarkt stehen Preise pro Kilogramm auf den Schildern, die Waren werden in Gramm abgewogen. Du rechnest um, rundest die Preise auf Cent '
 'und vergleichst Gewichte, die mal als Bruch und mal als Dezimalzahl angegeben sind.', [MA, RU, DB, VG], [
 zahl('a', 'Am Obststand kaufst du 3 Tüten Äpfel mit je 850 g. Wie viel wiegen die Äpfel zusammen in Kilogramm?', 2.55, '3 * 850 / 1000',
      'Gegeben: 3 Tüten zu je 850 g. Gesucht: Gesamtgewicht in kg. Ansatz: erst in g, dann in kg umrechnen (1 kg = 1000 g). Rechnung: 3 · 850 = 2550; 2550 g = (2550 : 1000) kg = 2,55 kg. Antwort: Die Äpfel wiegen 2,55 kg.',
      'Rechne erst alles in Gramm zusammen. Wie viele Gramm sind 1 kg?', MA, einheit='kg'),
 zahl('b', 'Das Schild nennt 2,48 € je Kilogramm. Die Äpfel wiegen 2,55 kg (Teil a). Wie viel kosten sie, auf Cent gerundet?', 6.32, 'round(2.55 * 2.48, 2)',
      'Gegeben: 2,55 kg, Preis 2,48 € je kg. Gesucht: Preis, auf Cent (zwei Stellen) gerundet. Ansatz: Gewicht mal Kilopreis. Rechnung: 2,55 · 2,48 = 6,324; die dritte Stelle ist 4, also abrunden: 6,32. '
      'Antwort: Die Äpfel kosten 6,32 €.',
      'Multipliziere die beiden Dezimalzahlen und runde dann auf zwei Stellen nach dem Komma.', RU, einheit='€'),
 luecken('c', 'Eine Tüte Kirschen wiegt 0,375 kg. Schreibe 0,375 als vollständig gekürzten Bruch von 1 kg.', '□/□', 'Trage zuerst den Zähler, dann den Nenner ein', [3, 8], ['3', '8'],
      '0,375 sind 375 Tausendstel: 375/1000. Kürzen mit 125: 375 : 125 = 3 und 1000 : 125 = 8. Antwort: 0,375 = 3/8. Probe: 3 : 8 = 0,375.',
      'Die letzte Stelle von 0,375 sind Tausendstel. Welche Zahl teilt 375 und 1000 gleichzeitig?', DB),
 auswahl('d', 'Drei Tüten Beeren: Die erste wiegt 3/8 kg (Teil c), die zweite 0,38 kg, die dritte 37/100 kg. Wie lautet die Reihenfolge von leicht nach schwer?',
      '37/100 < 3/8 < 0,38', ['0,38 < 3/8 < 37/100', '3/8 < 37/100 < 0,38'],
      'Gegeben: 3/8, 0,38, 37/100. Gesucht: Reihenfolge von leicht nach schwer. Ansatz: alles als Dezimalzahl schreiben. Rechnung: 3/8 = 3 : 8 = 0,375; 37/100 = 0,37; 0,38 bleibt. '
      'Antwort: 0,37 < 0,375 < 0,38, also 37/100 < 3/8 < 0,38. Falsch: 0,38 < 3/8 < 37/100 ist die umgekehrte Reihenfolge (von schwer nach leicht); '
      '3/8 < 37/100 < 0,38 entsteht, wenn man 3/8 mit 0,3 ansetzt und die Teilung 3 : 8 nicht ausführt.',
      'Teile bei 3/8 den Zähler durch den Nenner und vergleiche dann alle drei Dezimalzahlen stellenweise.', VG, pos=1),
 zahl('e', 'Du kaufst die Äpfel für 6,32 € (Teil b) und eine Tüte mit 0,375 kg Kirschen zu 7,90 € je kg. Der Preis der Kirschen wird auf Cent gerundet. Du zahlst mit einem 20-€-Schein. Wie viel Rückgeld bekommst du?',
      10.72, '20 - 6.32 - round(0.375 * 7.9, 2)',
      'Gegeben: Äpfel 6,32 €, Kirschen 0,375 kg zu 7,90 € je kg, gezahlt 20 €. Gesucht: Rückgeld. Ansatz: Kirschenpreis gerundet, dann Summe von 20 € abziehen. '
      'Rechnung: 0,375 · 7,90 = 2,9625; gerundet 2,96 €. 6,32 + 2,96 = 9,28; 20 − 9,28 = 10,72. Antwort: Du bekommst 10,72 € zurück.',
      'Runde den Kirschenpreis zuerst auf Cent. Dann ziehst du beide Preise vom Schein ab.', RU, einheit='€')])

# ============================================================ 6-rezept
BG, BM, DM = B(BR, 'gemischte_zahlen'), B('bruch.rechnen', 'brueche_mal'), B('bruch.rechnen', 'dezimal_mal')
schreibe(6, '6-rezept', 'Rezept für die Klassenfeier',
 'Für den Schulbasar backt ihr Blechkuchen und kocht Kartoffelsalat. Das Rezept gilt für 4 Bleche Kuchen und 4 Schüsseln Salat. Für den Schulbasar macht ihr statt 4 Blechen Kuchen und 4 Schüsseln Salat jeweils 18. '
 'Du rechnest die Mengen um und prüfst, ob das Geld der Kasse reicht.', [BG, BM, DM, DS], [
 luecken('a', 'Für 4 Schüsseln braucht der Kartoffelsalat 7/2 kg Kartoffeln. Schreibe 7/2 als gemischte Zahl.', '□ □/□', 'Trage ganze Zahl, Zähler und Nenner ein, in dieser Reihenfolge', [3, 1, 2], ['3', '1', '2'],
      '7/2 heißt: 7 geteilt durch 2 ergibt 3 Rest 1. Die ganze Zahl ist 3, der Rest 1 wird zum Zähler, der Nenner bleibt 2. Antwort: 7/2 = 3 1/2. Probe: 3 · 2 + 1 = 7, also 7/2.',
      'Wie oft passt 2 ganz in 7, und was bleibt übrig?', BG),
 zahl('b', 'Der Kuchen braucht für 4 Bleche 2/3 kg Zucker. Für 18 Bleche wird die Menge mit 18/4 = 9/2 malgenommen. Wie viel Zucker braucht ihr in kg?', 3, '2 / 3 * 9 / 2',
      'Gegeben: 2/3 kg für 4 Bleche, Faktor 9/2. Gesucht: Menge für 18 Bleche. Ansatz: Bruch mal Bruch, Zähler mal Zähler, Nenner mal Nenner (vorher kürzen). '
      'Rechnung: 2/3 · 9/2 = 18/6 = 3 (kürzen: die 2 gegen die 2, die 9 durch 3 und die 3 durch 3). Antwort: Ihr braucht 3 kg Zucker.',
      'Multipliziere die Zähler und die Nenner und kürze das Ergebnis.', BM, einheit='kg'),
 zahl('c', 'Der Zucker kostet 1,35 € je kg. Ihr braucht 3 kg Zucker (Teil b). Wie viel kostet der Zucker?', 4.05, '3 * 1.35',
      'Gegeben: 3 kg, 1,35 € je kg. Gesucht: Preis. Ansatz: Menge mal Preis je kg. Rechnung: 3 · 1,35 = 4,05. Antwort: Der Zucker kostet 4,05 €.',
      'Du multiplizierst 3 mit der Dezimalzahl 1,35.', DM, einheit='€'),
 zahl('d', 'Für 4 Schüsseln braucht der Kartoffelsalat 3,5 kg Kartoffeln (Teil a). Wie viele kg Kartoffeln braucht ihr für 18 Schüsseln?', 15.75, '3.5 / 4 * 18',
      'Gegeben: 4 Schüsseln brauchen 3,5 kg. Gesucht: Menge für 18 Schüsseln. Ansatz: Dreisatz über eine Schüssel. Rechnung: 3,5 kg : 4 = 0,875 kg für 1 Schüssel; 0,875 · 18 = 15,75. Antwort: Ihr braucht 15,75 kg Kartoffeln.',
      'Berechne zuerst die Menge für eine einzige Schüssel.', DS, einheit='kg'),
 auswahl('e', 'Die Kartoffeln (15,75 kg, Teil d) kosten 1,20 € je kg, der Zucker kostet 4,05 € (Teil c). In der Kasse sind 25 €. Welche Aussage stimmt?',
      'Es reicht: Die Kosten sind 22,95 €, es bleiben 2,05 € übrig',
      ['Es reicht nicht: 15,75 · 1,20 = 189 €, das ist schon viel mehr als 25 €', 'Es reicht: 15,75 € + 1,20 € + 4,05 € = 21 €, es bleiben 4 € übrig'],
      'Gegeben: 15,75 kg zu 1,20 € je kg, Zucker 4,05 €, Kasse 25 €. Gesucht: Reicht das Geld? Ansatz: Kartoffelpreis mit Dezimal-Multiplikation, dazu den Zucker, von 25 € abziehen. '
      'Rechnung: 15,75 · 1,20 = 18,90; 18,90 + 4,05 = 22,95; 25 − 22,95 = 2,05. Antwort: Es reicht, 2,05 € bleiben übrig. Falsch: 189 € entsteht, wenn man das Komma falsch setzt '
      '(Kommastellen zählen: 1575 · 120 = 189000, beide Faktoren haben zusammen 4 Nachkommastellen, also 18,9000 = 18,90); '
      '15,75 + 1,20 + 4,05 addiert die Preise je kg mit den Kilogramm, statt mit der Menge zu multiplizieren.',
      'Rechne den Kartoffelpreis mit Menge mal Preis je kg. Zähle beim Komma die Nachkommastellen beider Faktoren.', DM, pos=1)])

# ============================================================ 6-teppichboden
TR, ZU, RE = B('messen.flaechen_vielecke', 'trapez'), B('messen.flaechen_vielecke', 'zusammengesetzt'), B('messen.flaechen', 'rechteck')
schreibe(6, '6-teppichboden', 'Teppichboden',
 'Dein Zimmer bekommt einen neuen Teppichboden. Es ist ein Rechteck mit einem trapezförmigen Erker, und ein Einbauschrank steht fest im Raum. '
 'Du berechnest die Fläche, die wirklich belegt wird, und den Preis.', [TR, ZU, RE, DM], [
 zahl('a', 'Das Zimmer ist 6 m lang und 4,5 m breit. Wie groß ist die Grundfläche des Rechtecks?', 27, '6 * 4.5',
      'Gegeben: Länge 6 m, Breite 4,5 m. Gesucht: Flächeninhalt. Ansatz: Länge mal Breite. Rechnung: 6 · 4,5 = 27. Antwort: Das Zimmer hat 27 m².', 'Rechteck: Länge mal Breite.', RE, einheit='m²'),
 zahl('b', 'Der Erker ist ein Trapez. Die beiden parallelen Seiten sind 4 m und 2 m lang, der Abstand zwischen ihnen (die Höhe) beträgt 1,5 m. Wie groß ist die Fläche des Erkers?', 4.5, '(4 + 2) / 2 * 1.5',
      'Gegeben: parallele Seiten a = 4 m, c = 2 m, Höhe h = 1,5 m. Gesucht: Trapezfläche. Ansatz: A = (a + c) : 2 · h. Rechnung: (4 + 2) : 2 = 3; 3 · 1,5 = 4,5. Antwort: Der Erker hat 4,5 m².',
      'Beim Trapez nimmst du den Mittelwert der beiden parallelen Seiten mal die Höhe.', TR, einheit='m²'),
 zahl('c', 'Das Zimmer hat 27 m² (Teil a), der Erker 4,5 m² (Teil b). Der Einbauschrank ist 2 m lang und 0,6 m breit und bekommt keinen Teppich. Wie viel Quadratmeter Teppich werden gebraucht?', 30.3, '27 + 4.5 - 2 * 0.6',
      'Gegeben: Zimmer 27 m², Erker 4,5 m², Schrank 2 m · 0,6 m. Gesucht: Teppichfläche. Ansatz: Zimmer + Erker − Schrankfläche. Rechnung: 2 · 0,6 = 1,2; 27 + 4,5 − 1,2 = 30,3. Antwort: Es werden 30,3 m² gebraucht.',
      'Rechne die Fläche des Schranks aus und ziehe sie von der Summe aus Zimmer und Erker ab.', ZU, einheit='m²'),
 zahl('d', 'Der Teppich kostet 14,50 € je Quadratmeter. Gebraucht werden 30,3 m² (Teil c). Wie viel kostet der Teppich?', 439.35, '30.3 * 14.5',
      'Gegeben: 30,3 m², 14,50 € je m². Gesucht: Gesamtpreis. Ansatz: Fläche mal Preis je m². Rechnung: 30,3 · 14,5 = 439,35. Antwort: Der Teppich kostet 439,35 €.',
      'Multipliziere die beiden Dezimalzahlen und achte auf die Nachkommastellen (1 + 1 = 2).', DM, einheit='€'),
 auswahl('e', 'Ein Freund rechnet dein Zimmer nach, macht aber einen Fehler. Welche Rechnung ergibt die richtige Teppichfläche (Zimmer 27 m², Erker (4 m + 2 m) : 2 · 1,5 m, Schrank 2 m · 0,6 m)?',
      '27 + 4,5 − 1,2 = 30,3', ['27 + 6 − 1,2 = 31,8', '27 + 4,5 + 1,2 = 32,7', '27 + 4,5 − 2 − 0,6 = 28,9'],
      'Gegeben: Zimmer 27 m², Erker 4,5 m², Schrank 1,2 m². Gesucht: richtige Gesamtfläche. Ansatz: Zimmer plus Erker minus Schrank. Rechnung: 27 + 4,5 = 31,5; 31,5 − 1,2 = 30,3. '
      'Antwort: 27 + 4,5 − 1,2 = 30,3. Falsch: 27 + 6 − 1,2 rechnet den Erker als Rechteck 4 m · 1,5 m = 6 m² (Trapez nicht gemittelt); 27 + 4,5 + 1,2 addiert den Schrank statt ihn abzuziehen; '
      '27 + 4,5 − 2 − 0,6 zieht Länge und Breite des Schranks einzeln ab statt seiner Fläche 1,2 m².',
      'Prüfe bei jeder Rechnung: Ist der Erker ein Trapez? Wird der Schrank als Fläche abgezogen?', ZU, pos=2)])

# ============================================================ 6-regentonne
LI, VZ, OB, ZE = B('messen.volumen', 'liter'), B('messen.volumen', 'zusammengesetzt'), B('messen.flaechen_vielecke', 'oberflaeche'), B(EH, 'zeit')
schreibe(6, '6-regentonne', 'Regentonne',
 'Im Schulgarten steht eine quaderförmige Regentonne. Sie sammelt das Regenwasser vom Dach, mit dem die Beete gegossen werden. '
 'Du berechnest, wie viel hineinpasst, wie lange sie sich füllt und ob das Wasser für die Beete reicht.', [LI, VZ, OB, ZE], [
 zahl('a', 'Die Regentonne ist innen 12 dm lang, 5 dm breit und 8 dm hoch. Wie viele Liter passen hinein, wenn sie ganz gefüllt wird? (1 dm³ = 1 Liter)', 480, '12 * 5 * 8',
      'Gegeben: 12 dm · 5 dm · 8 dm. Gesucht: Volumen in Liter. Ansatz: V = Länge · Breite · Höhe; 1 dm³ sind 1 l. Rechnung: 12 · 5 = 60; 60 · 8 = 480 dm³ = 480 l. Antwort: Es passen 480 Liter hinein.',
      'Volumen eines Quaders: Länge mal Breite mal Höhe. Ein Würfel mit 1 dm Kantenlänge fasst genau 1 Liter.', LI, einheit='l'),
 zahl('b', 'Neben die Tonne (480 l, Teil a) wird ein zweiter Behälter gestellt: ein Quader mit 5 dm Länge, 5 dm Breite und 8 dm Höhe. Wie viele Liter fassen beide Behälter zusammen?', 680, '12 * 5 * 8 + 5 * 5 * 8',
      'Gegeben: Tonne 12 · 5 · 8 dm, Behälter 5 · 5 · 8 dm. Gesucht: Gesamtvolumen in Liter. Ansatz: beide Quader einzeln berechnen und addieren. Rechnung: 12 · 5 · 8 = 480; 5 · 5 · 8 = 200; 480 + 200 = 680. '
      'Antwort: Zusammen fassen sie 680 Liter.', 'Berechne beide Quader einzeln und zähle die Volumen zusammen.', VZ, einheit='l'),
 luecken('c', 'Die Tonne (12 dm lang, 5 dm breit, 8 dm hoch) soll innen mit Folie ausgekleidet werden, oben bleibt sie offen. Berechne die Fläche des Bodens, der beiden langen Wände, der beiden kurzen Wände und die Gesamtfläche.',
      'Boden □ dm², lange Wände □ dm², kurze Wände □ dm², zusammen □ dm²', 'Trage die vier Zahlen in dieser Reihenfolge ein', [60, 192, 80, 332],
      ['12 * 5', '2 * 12 * 8', '2 * 5 * 8', '12 * 5 + 2 * 12 * 8 + 2 * 5 * 8'],
      'Boden: 12 · 5 = 60. Lange Wände (2 Stück, 12 dm breit, 8 dm hoch): 2 · 12 · 8 = 192. Kurze Wände (2 Stück, 5 dm breit, 8 dm hoch): 2 · 5 · 8 = 80. Zusammen: 60 + 192 + 80 = 332. Ohne Deckel gehört keine Deckelfläche dazu.',
      'Eine offene Quader-Kiste hat einen Boden und vier Wände, aber keinen Deckel.', OB),
 zahl('d', 'Die Tonne fasst 480 l (Teil a). Es regnet, und die Dachrinne bringt 64 Liter pro Stunde hinein. Nach wie vielen Minuten ist die leere Tonne voll?', 450, '480 / 64 * 60',
      'Gegeben: 480 l, 64 l je Stunde. Gesucht: Zeit in Minuten. Ansatz: Stunden berechnen, dann in Minuten umrechnen (1 h = 60 min). Rechnung: 480 : 64 = 7,5 h; 7,5 · 60 = 450 min. Antwort: Nach 450 Minuten (7 Stunden 30 Minuten) ist die Tonne voll.',
      'Rechne zuerst in Stunden. 0,5 Stunden sind wie viele Minuten?', ZE, einheit='min'),
 auswahl('e', 'Du gießt täglich drei volle Kannen zu je 12 Litern aus der ersten Tonne. Es kommt kein Wasser nach. Die Tonne ist voll mit 480 Litern (Teil a). Reicht das Wasser für 14 Tage?',
      'Nein: 14 Tage brauchen 14 · 36 l = 504 l, das ist mehr als 480 l; es reicht nur für 13 volle Tage',
      ['Ja, rund 13,3 Tage runde ich auf 14 volle Tage auf', 'Ja: 36 l · 14 = 480 l, das passt genau in die Tonne'],
      'Gegeben: 3 Kannen · 12 l am Tag, 480 l Vorrat, 14 Tage. Gesucht: Reicht das Wasser? Ansatz: Tagesverbrauch, dann Bedarf für 14 Tage. Rechnung: 3 · 12 = 36 l je Tag; 36 · 14 = 504 l; 480 : 36 ≈ 13,3. '
      'Antwort: 504 l sind mehr als 480 l, es reicht nur für 13 volle Tage (13 · 36 = 468 l). Falsch: „13,3 Tage auf 14 aufrunden“ geht nicht, denn nach 13 Tagen sind erst 468 l verbraucht und nur noch 12 l übrig, für den 14. Tag fehlen 24 l (man darf hier nur abrunden); „36 · 14 = 480“ ist ein Rechenfehler (richtig 504).',
      'Rechne aus, wie viel Wasser 14 Tage brauchen, und vergleiche mit 480 l.', LI, pos=2)])

# ============================================================ 6-groessenordnungen
GW, KW, NE, ZH = B('zahlen.potenzen_zehner', 'gross_wissenschaftlich'), B('zahlen.potenzen_zehner', 'klein_wissenschaftlich'), B('terme.potenzgesetze', 'negativer_exponent'), B('zahlen.potenzen_basis', 'zehner')
schreibe(6, '6-groessenordnungen', 'Größenordnungen',
 'Vom Menschenhaar bis zum Mond: In der Wissenschaft schreibt man sehr große und sehr kleine Zahlen mit Zehnerpotenzen. '
 'Du rechnest mit der Entfernung zum Mond, der Dicke eines Haares und der Geschwindigkeit des Lichts.', [GW, KW, NE, ZH], [
 luecken('a', 'Der Mond ist im Mittel 384 000 km von der Erde entfernt. Schreibe die Zahl in der Form (Zahl zwischen 1 und 10) · 10^(Hochzahl).', '384 000 km = □ · 10^□ km', 'Trage zuerst die Zahl vor dem Malpunkt, dann die Hochzahl ein', [3.84, 5], ['3.84', '5'],
      'Das Komma wandert von hinten so weit nach vorn, bis genau eine Stelle vor dem Komma steht: 384 000 = 3,84 · 100 000. Das Komma springt 5 Stellen, also ist die Hochzahl 5. Antwort: 3,84 · 10^5 km. Probe: 3,84 · 100 000 = 384 000.',
      'Wie viele Stellen musst du das Komma nach links schieben, damit nur noch eine Ziffer vor dem Komma steht?', GW),
 luecken('b', 'Ein Menschenhaar ist etwa 0,00005 m dick. Schreibe die Zahl in der Form (Zahl zwischen 1 und 10) · 10^(−Hochzahl).', '0,00005 m = □ · 10^(−□) m', 'Trage zuerst die Zahl vor dem Malpunkt, dann die Hochzahl ohne Minuszeichen ein', [5, 5], ['5', '5'],
      'Das Komma wandert von 0,00005 nach rechts, bis die erste von null verschiedene Ziffer vor dem Komma steht: 5 Stellen. Antwort: 5 · 10^(−5) m. Probe: 5 : 100 000 = 0,00005.',
      'Wie viele Stellen schiebst du das Komma nach rechts, bis es hinter der 5 steht?', KW),
 zahl('c', 'In 1 mm = 10^(−3) m sollen Haare nebeneinanderliegen. Ein Haar ist 5 · 10^(−5) m dick (Teil b). Wie viele Haare passen in 1 mm?', 20, '(1 / 10 ** 3) / (5 / 10 ** 5)',
      'Gegeben: 1 mm = 10^(−3) m, Haardicke 5 · 10^(−5) m. Gesucht: Anzahl Haare. Ansatz: 10^(−3) m geteilt durch 5 · 10^(−5) m. Rechnung: 10^(−3) = 0,001 und 5 · 10^(−5) = 0,00005; 0,001 : 0,00005 = 20. '
      'Antwort: 20 Haare. Probe: 20 · 0,00005 = 0,001.',
      'Schreibe beide Längen als Dezimalzahl: 10^(−3) m = 0,001 m und 5 · 10^(−5) m = 0,00005 m. Wie oft passt die kleine Zahl in die große?', NE, einheit='Haare'),
 zahl('d', 'Licht legt 3 · 10^5 km in jeder Sekunde zurück. Der Mond ist 3,84 · 10^5 km entfernt (Teil a). Wie viele Sekunden braucht das Licht bis zum Mond?', 1.28, '3.84 * 10 ** 5 / (3 * 10 ** 5)',
      'Gegeben: Strecke 3,84 · 10^5 km, Geschwindigkeit 3 · 10^5 km je Sekunde. Gesucht: Zeit. Ansatz: Zeit = Strecke : Geschwindigkeit. Rechnung: (3,84 · 10^5) : (3 · 10^5) = 3,84 : 3 = 1,28, denn 10^5 : 10^5 = 1. '
      'Antwort: Das Licht braucht 1,28 Sekunden.',
      'Beide Zahlen haben 10^5. Was passiert beim Teilen mit den Zehnerpotenzen?', ZH, einheit='s'),
 auswahl('e', 'Ein Sandkorn ist 4 · 10^(−4) m dick, ein Haar 5 · 10^(−5) m (Teil b). Welche Aussage stimmt?',
      'Das Sandkorn ist 8-mal so dick wie das Haar, denn 4 · 10^(−4) = 40 · 10^(−5) und 40 : 5 = 8',
      ['Das Haar ist dicker, denn 5 ist größer als 4', 'Das Sandkorn ist 80-mal so dick, denn 4 : 5 = 0,8 und 10^(−4) : 10^(−5) = 100'],
      'Gegeben: Sandkorn 4 · 10^(−4) m, Haar 5 · 10^(−5) m. Gesucht: Vergleich. Ansatz: beide mit der gleichen Zehnerpotenz schreiben. Rechnung: 4 · 10^(−4) = 40 · 10^(−5); (40 · 10^(−5)) : (5 · 10^(−5)) = 40 : 5 = 8. '
      'Antwort: 8-mal so dick. Probe: 0,0004 : 0,00005 = 8. Falsch: „5 ist größer als 4“ übersieht die Hochzahlen (10^(−5) ist zehnmal kleiner als 10^(−4)); '
      '10^(−4) : 10^(−5) ist nicht 100, sondern 0,0001 : 0,00001 = 10 (dann 0,8 · 10 = 8).',
      'Schreibe beide Dicken mit der gleichen Zehnerpotenz, dann kannst du die Zahlen vor dem Malpunkt vergleichen.', NE, pos=1)])

# ============================================================ 6-sparbuch
RA, JZ, ZS = B('bruch.prozent', 'rabatt_aufschlag'), B('finanzen.zinsen', 'jahreszinsen'), B('finanzen.zinsen', 'zinssatz')
schreibe(6, '6-sparbuch', 'Sparbuch und Sonderangebot',
 'Du möchtest ein Tablet kaufen, das 340 € kostet. Im Laden gibt es gerade ein Sonderangebot, und deine Bank bietet ein Sparbuch an. '
 'Du rechnest nach, was sich besser lohnt.', [RA, JZ, ZS, RU], [
 zahl('a', 'Das Tablet kostet 340 €. Im Sonderangebot gibt es 15 % Rabatt. Wie viel kostet das Tablet im Sonderangebot?', 289, '340 - 340 * 15 / 100',
      'Gegeben: Preis 340 €, Rabatt 15 %. Gesucht: neuer Preis. Ansatz: Rabatt ausrechnen und abziehen. Rechnung: 15 % von 340 € sind 340 : 100 · 15 = 51 €; 340 − 51 = 289. Antwort: Das Tablet kostet 289 €.',
      'Berechne erst, wie viel Euro 15 % von 340 € sind, und ziehe diesen Betrag vom Preis ab.', RA, einheit='€'),
 zahl('b', 'Alternativ legst du die 340 € auf ein Sparbuch mit 2,5 % Zinsen im Jahr. Wie viel Zinsen bekommst du nach einem Jahr?', 8.5, '340 * 2.5 / 100',
      'Gegeben: Kapital 340 €, Zinssatz 2,5 %. Gesucht: Jahreszinsen. Ansatz: Zinsen = Kapital : 100 · Zinssatz. Rechnung: 340 : 100 = 3,40; 3,40 · 2,5 = 8,50. Antwort: Du bekommst 8,50 € Zinsen.',
      'Zinsen sind ein Prozentwert: das Kapital ist der Grundwert.', JZ, einheit='€'),
 zahl('c', 'Eine zweite Bank zahlt für 1 600 € Guthaben nach einem Jahr 44 € Zinsen. Wie hoch ist der Zinssatz in Prozent?', 2.75, '44 / 1600 * 100',
      'Gegeben: Kapital 1 600 €, Jahreszinsen 44 €. Gesucht: Zinssatz in %. Ansatz: Zinsen : Kapital, dann mal 100. Rechnung: 44 : 1600 = 0,0275; 0,0275 · 100 = 2,75. Antwort: Der Zinssatz beträgt 2,75 %.',
      'Wie viel Prozent von 1 600 € sind 44 €?', ZS, einheit='%'),
 zahl('d', 'Du legst den Sonderpreis von 289 € (Teil a) bei der zweiten Bank zu 2,75 % (Teil c) an. Wie hoch sind die Zinsen nach einem Jahr, auf Cent gerundet?', 7.95, 'round(289 * 2.75 / 100, 2)',
      'Gegeben: Kapital 289 €, Zinssatz 2,75 %. Gesucht: Zinsen, auf Cent gerundet. Ansatz: Kapital mal Zinssatz durch 100. Rechnung: 289 · 2,75 : 100 = 7,9475; dritte Nachkommastelle ist 7, also aufrunden: 7,95. Antwort: 7,95 € Zinsen.',
      'Rechne mit 289 · 2,75 : 100 und runde dann auf zwei Stellen nach dem Komma.', RU, einheit='€'),
 auswahl('e', 'Der Rabatt von 15 % auf das Tablet (340 €, Teil a) und die Zinsen, wenn du 340 € ein Jahr zu 2,75 % anlegst (Teil c), sind zwei Eurobeträge. Welcher Eurobetrag ist größer?',
      'Der Rabatt: Er spart 51 €, die Zinsen auf 340 € zu 2,75 % betragen nur 9,35 €',
      ['Die Zinsen: 340 € · 2,75 = 935 €, das ist mehr als der Rabatt', 'Die Zinsen, denn 9,35 € sind mehr als 5,10 € Rabatt'],
      'Gegeben: 340 €, Rabatt 15 %, Zinssatz 2,75 %. Gesucht: Rabatt in € und Zinsen in € vergleichen. Ansatz: beide als Prozentwert von 340 € berechnen. Rechnung: 340 : 100 · 15 = 51 €; 340 : 100 · 2,75 = 9,35 €. '
      'Antwort: 51 € ist mehr als 9,35 €. Falsch: 340 · 2,75 = 935 vergisst das Teilen durch 100; „5,10 € Rabatt“ entsteht, wenn man 1,5 % statt 15 % von 340 € nimmt (340 : 100 · 1,5 = 5,10); der Rabatt beträgt aber 15 %, also 51 €.',
      'Rechne beide Prozentwerte in Euro aus, dann kannst du sie vergleichen. Achte auf das Komma beim Rabatt: 15 % sind nicht 1,5 %, denn 1,5 % von 340 € wären nur 5,10 €.', RA, pos=2)])

# ============================================================ 6-klassenumfrage
RH, KD, MW, PS = B('daten.darstellen', 'relative_haeufigkeit'), B('daten.darstellen', 'kreisdiagramm'), B('daten.kennwerte', 'mittelwert'), B('bruch.prozent', 'prozentsatz')
schreibe(6, '6-klassenumfrage', 'Klassenumfrage',
 'Für den Sporttag befragt die Klassensprecherin alle 20 Kinder nach ihrer Lieblingssportart. Es gibt vier Antworten: Fußball (8 Kinder), Schwimmen (5), Tanzen (4) und Tischtennis (3). '
 'Du wertest die Umfrage aus.', [RH, KD, MW, PS], [
 zahl('a', 'Von 20 befragten Kindern wählen 8 Fußball. Wie groß ist die relative Häufigkeit von Fußball als Dezimalzahl?', 0.4, '8 / 20',
      'Gegeben: 8 von 20 Kindern. Gesucht: relative Häufigkeit. Ansatz: absolute Häufigkeit durch Gesamtzahl. Rechnung: 8 : 20 = 0,4. Antwort: Die relative Häufigkeit ist 0,4.', 'Relative Häufigkeit = Anzahl der Treffer geteilt durch die Gesamtzahl.', RH),
 luecken('b', 'Die Umfrage (Fußball 8, Schwimmen 5, Tanzen 4, Tischtennis 3 Kinder, zusammen 20) soll in einem Kreisdiagramm dargestellt werden. Wie groß sind die Winkel der vier Kreisausschnitte?',
      'Fußball □°, Schwimmen □°, Tanzen □°, Tischtennis □°', 'Trage die vier Winkel in dieser Reihenfolge ein', [144, 90, 72, 54], ['360 / 20 * 8', '360 / 20 * 5', '360 / 20 * 4', '360 / 20 * 3'],
      'Der ganze Kreis hat 360° für 20 Kinder, ein Kind entspricht 360° : 20 = 18°. Fußball: 8 · 18° = 144°; Schwimmen: 5 · 18° = 90°; Tanzen: 4 · 18° = 72°; Tischtennis: 3 · 18° = 54°. Probe: 144 + 90 + 72 + 54 = 360.',
      'Berechne zuerst, welcher Winkel zu einem einzigen Kind gehört.', KD),
 zahl('c', 'Die 8 Fußballkinder sagen, wie viele Stunden sie pro Woche Sport machen: 3, 4, 4, 5, 2, 6, 4 und 4 Stunden. Wie groß ist der Mittelwert?', 4, '(3 + 4 + 4 + 5 + 2 + 6 + 4 + 4) / 8',
      'Gegeben: 3, 4, 4, 5, 2, 6, 4, 4 Stunden (8 Werte). Gesucht: Mittelwert. Ansatz: Summe aller Werte geteilt durch die Anzahl. Rechnung: 3 + 4 + 4 + 5 + 2 + 6 + 4 + 4 = 32; 32 : 8 = 4. Antwort: Der Mittelwert beträgt 4 Stunden.',
      'Zähle alle Werte zusammen und teile durch die Anzahl der Werte.', MW, einheit='Stunden'),
 zahl('d', 'Schwimmen wählen 5 Kinder und Tischtennis 3 Kinder, zusammen also 8 von 20 Kindern. Wie viel Prozent der Klasse sind das?', 40, '8 / 20 * 100',
      'Gegeben: 8 von 20 Kindern. Gesucht: Prozentsatz. Ansatz: Anteil als Bruch, dann mal 100. Rechnung: 8 : 20 = 0,4; 0,4 · 100 = 40. Antwort: Das sind 40 %.', 'Wie viel Prozent sind 8 von 20? Erweitere den Bruch auf den Nenner 100.', PS, einheit='%'),
 auswahl('e', 'Fußball (8 Kinder, Winkel 144°) und Tanzen (4 Kinder, Winkel 72°) zusammen: Welche Aussage über die 20 Kinder stimmt?',
      'Zusammen 12 von 20 Kindern, das sind 60 %, und im Kreisdiagramm 216°',
      ['Zusammen 12 Kinder, das sind 12 %', 'Zusammen 60 %, und im Kreisdiagramm 60°'],
      'Gegeben: Fußball 8, Tanzen 4, insgesamt 20 Kinder. Gesucht: Anteil und Winkel. Ansatz: Kinder addieren, dann Prozentsatz und Winkel bestimmen. Rechnung: 8 + 4 = 12; 12 : 20 = 0,6 = 60 %; 144° + 72° = 216° (oder 0,6 · 360° = 216°). '
      'Antwort: 12 von 20, 60 %, 216°. Falsch: „12 %“ nimmt die Kinderzahl als Prozentzahl, obwohl 20 und nicht 100 Kinder befragt wurden; „60°“ übernimmt die Prozentzahl als Gradzahl (60 % sind 216°).',
      'Rechne aus, welcher Anteil von 20 Kindern 12 Kinder sind. Der volle Kreis hat 360°.', PS, pos=0)])

# ============================================================ 7-seerosenteich
SS, MU, PA, ZF = B('terme.aufstellen', 'sachsituation'), B('terme.aufstellen', 'muster'), B('terme.potenzgesetze_natuerlich', 'anwenden'), B('terme.umformen', 'zusammenfassen')
schreibe(7, '7-seerosenteich', 'Seerosenteich',
 'Im Schulteich schwimmen am Anfang 3 Seerosen. Der Hausmeister hat beobachtet: Jede Woche verdoppelt sich die Zahl der Pflanzen. '
 'Du beschreibst das Wachstum mit Termen und Potenzen und rechnest damit voraus.', [SS, MU, PA, ZF], [
 luecken('a', 'Anfangs sind es 3 Seerosen, jede Woche doppelt so viele: nach 1 Woche 6, nach 2 Wochen 12, nach 3 Wochen 24. Gib die Anzahl N der Seerosen nach n Wochen als Term an.', 'N = □ · □^n', 'Trage die Startzahl und den Faktor ein, mit dem du die Pflanzenzahl jede Woche multiplizierst.', [3, 2], ['3', '2'],
      'Das Muster: 3, 3 · 2, 3 · 2 · 2, 3 · 2 · 2 · 2. Nach n Wochen wurde n-mal mit 2 multipliziert, also 3 · 2^n. Probe für n = 3: 3 · 2^3 = 3 · 8 = 24.',
      'Welche Zahl steht am Anfang, und womit wird in jedem Schritt malgenommen? Wie oft passiert das nach n Wochen?', MU),
 zahl('b', 'Nach n Wochen gibt es 3 · 2^n Seerosen. Jede Pflanze bedeckt 0,5 m² Wasserfläche. Die bedeckten Flächen überlappen sich nicht. Wie viel Quadratmeter sind nach 6 Wochen bedeckt?', 96, '3 * 2 ** 6 * 0.5',
      'Gegeben: Anzahl 3 · 2^n, Fläche je Pflanze 0,5 m², n = 6. Gesucht: bedeckte Fläche. Ansatz: Fläche = Anzahl · 0,5. Rechnung: 2^6 = 64; 3 · 64 = 192 Pflanzen; 192 · 0,5 = 96. Antwort: Nach 6 Wochen sind 96 m² bedeckt.',
      'Rechne zuerst die Anzahl der Pflanzen in Woche 6 aus, dann die Fläche.', SS, einheit='m²'),
 zahl('c', 'Nach 3 Wochen gibt es 3 · 2^3 Pflanzen, nach 7 Wochen 3 · 2^7. Gib nur den Faktor an, mit dem du die Anzahl aus Woche 3 multiplizierst, um die Anzahl aus Woche 7 zu erhalten.', 16, '2 ** 4',
      'Gegeben: 3 · 2^7 und 3 · 2^3. Gesucht: Faktor von Woche 3 zu Woche 7. Ansatz: Von Woche 3 bis Woche 7 vergehen 4 Wochen, in jeder verdoppelt sich die Zahl. Rechnung: 2 · 2 · 2 · 2 = 16. Mit Potenzen: 2^7 = 2^3 · 2^4, der Faktor ist 2^4 = 16. '
      'Probe: 24 · 16 = 384 = 3 · 128. Antwort: Der Faktor ist 16.',
      'Wie oft verdoppelt sich die Zahl der Pflanzen von Woche 3 bis Woche 7?', PA),
 luecken('d', 'Im Teich A gibt es 3 · 2^n Seerosen, im Teich B 5 · 2^n. Fasse beide Teiche zusammen und berechne die Anzahl für n = 4 Wochen.', 'Zusammen □ · 2^n, nach 4 Wochen □ Seerosen', 'Trage zuerst die Zahl vor 2^n, dann die Anzahl nach 4 Wochen ein', [8, 128], ['3 + 5', '(3 + 5) * 2 ** 4'],
      '3 · 2^n + 5 · 2^n = (3 + 5) · 2^n = 8 · 2^n, denn gleiche Terme (hier 2^n) darf man zusammenfassen wie 3a + 5a = 8a. Für n = 4: 2^4 = 16; 8 · 16 = 128. Probe: 3 · 16 + 5 · 16 = 48 + 80 = 128.',
      'Klammere 2^n aus oder denke an 3a + 5a. Was ist 2^4?', ZF),
 auswahl('e', 'Beide Teiche zusammen haben nach n Wochen 8 · 2^n Seerosen (Teil d). Nach wie vielen Wochen sind es zum ersten Mal mehr als 1 000?',
      '7 Wochen: 8 · 2^7 = 8 · 128 = 1 024', ['125 Wochen: 1 000 : 8 = 125', '63 Wochen: 8 · 2n = 1 000 ergibt n = 62,5'],
      'Gegeben: 8 · 2^n, Ziel mehr als 1 000. Gesucht: kleinstes n. Ansatz: Wochen der Reihe nach einsetzen. Rechnung: für n = 6 gilt 8 · 64 = 512; für n = 7 gilt 8 · 128 = 1024. Antwort: Nach 7 Wochen (1 024 > 1 000). '
      'Falsch: „125 Wochen“ rechnet 1 000 : 8 und behandelt das Wachstum, als käme 2^n nicht vor; „63 Wochen“ liest 2^n als 2 · n (n = 62,5), aber 2^n heißt n-mal die 2 malnehmen.',
      'Setze n = 5, 6, 7 … in 8 · 2^n ein, bis du über 1 000 kommst.', PA, pos=2)])

# ============================================================ 7-fliesenornament
AS, SY, VS, KO = B('abbildungen.kongruenz', 'achsenspiegelung'), B('abbildungen.kongruenz', 'symmetrie'), B('abbildungen.kongruenz_teil2', 'verschiebung'), B('geometrie.grundbegriffe', 'koordinaten')
schreibe(7, '7-fliesenornament', 'Fliesenornament',
 'Ein Fliesenleger entwirft ein Ornament für den Schulflur. Eine dreieckige Fliese hat die Ecken A(1|1), B(4|1) und C(2|3) in einem Koordinatensystem; '
 'eine Längeneinheit entspricht 10 cm. Das Muster entsteht durch Spiegeln und Verschieben.', [AS, SY, VS, KO], [
 luecken('a', 'Die Fliese ABC wird an der y-Achse gespiegelt. Gib die Koordinaten des Bildpunkts von C(2|3) an.', 'C′(□|□)', 'Trage zuerst die x-, dann die y-Koordinate ein', [-2, 3], ['-2', '3'],
      'Bei der Spiegelung an der y-Achse bleibt die y-Koordinate gleich, und die x-Koordinate wechselt das Vorzeichen. Aus (2|3) wird (−2|3). Probe: C und C′ haben von der y-Achse jeweils den Abstand 2.',
      'Die y-Achse ist die senkrechte Achse. Welcher Wert ändert sich beim Spiegeln an ihr?', AS),
 zahl('b', 'Fliese ABC (A(1|1), B(4|1), C(2|3)) und ihr Spiegelbild A′B′C′ an der y-Achse (Teil a) bilden zusammen eine Figur. Das Dreieck ABC selbst hat keine Symmetrie, weil alle drei Seiten verschieden lang sind. Wie viele Symmetrieachsen hat die Gesamtfigur?', 1, '1',
      'Gegeben: Dreieck ABC mit drei verschieden langen Seiten (AB = 3, AC = √5, BC = √8) und sein Spiegelbild A′B′C′ an der y-Achse. Gesucht: Anzahl der Symmetrieachsen der Gesamtfigur. Ansatz: Eine Symmetrieachse bildet die Gesamtfigur auf sich selbst ab. '
      'Rechnung: Die Seiten sind verschieden lang. Darum kann keine Spiegelung ABC auf sich selbst abbilden. Sie müsste also die Dreiecke tauschen. B muss zu B′, weil dort dieselben beiden Seitenlängen zusammenstoßen (3 und √8). '
      'Die Mittelsenkrechte von BB′ ist die y-Achse. Nur sie kommt infrage, und sie passt: Sie bildet auch A auf A′ und C auf C′ ab. Antwort: Die Gesamtfigur hat genau 1 Symmetrieachse, die y-Achse.',
      'Ein Dreieck mit drei verschiedenen Seiten hat keine eigene Symmetrie. Welche Gerade vertauscht Fliese und Spiegelbild? Achte darauf, welcher Punkt auf B′ fallen muss.', SY),
 luecken('c', 'Das ganze Muster (Teil b) wird um 6 Einheiten nach rechts und um 4 Einheiten nach unten verschoben. Der Punkt B′(−4|1) wird dabei auf einen Bildpunkt abgebildet. Gib dessen Koordinaten an.', 'B″(□|□)', 'Trage zuerst die x-, dann die y-Koordinate ein', [2, -3], ['-4 + 6', '1 - 4'],
      'Nach rechts heißt: x-Koordinate plus 6. Nach unten heißt: y-Koordinate minus 4. Rechnung: −4 + 6 = 2; 1 − 4 = −3. Antwort: B″(2|−3).',
      'Nach rechts erhöht die x-Koordinate, nach unten verkleinert die y-Koordinate.', VS),
 zahl('d', 'Der Punkt B(4|1) und sein Spiegelpunkt B′(−4|1) liegen auf einer waagerechten Linie. Eine Längeneinheit sind 10 cm. Wie viele Zentimeter ist B von B′ entfernt?', 80, '(4 - (-4)) * 10',
      'Gegeben: B(4|1), B′(−4|1), 1 Einheit = 10 cm. Gesucht: Abstand in cm. Ansatz: gleiche y-Koordinate, also Unterschied der x-Koordinaten. Rechnung: 4 − (−4) = 8 Einheiten; 8 · 10 cm = 80 cm. Antwort: 80 cm.',
      'Punkte mit gleicher y-Koordinate: Zähle die Einheiten auf der x-Achse zwischen 4 und −4.', KO, einheit='cm'),
 auswahl('e', 'Der Punkt C(2|3) wird zuerst um 6 nach rechts und 4 nach unten verschoben und dann an der y-Achse gespiegelt. Wo landet er?',
      '(−8|−1)', ['(4|−1)', '(8|1)', '(8|−1)'],
      'Gegeben: C(2|3), Verschiebung (6 nach rechts, 4 nach unten), dann Spiegelung an der y-Achse. Gesucht: Endpunkt. Ansatz: Schritt für Schritt in der angegebenen Reihenfolge. Rechnung: Verschieben: (2 + 6|3 − 4) = (8|−1); '
      'Spiegeln an der y-Achse: x wechselt das Vorzeichen, (−8|−1). Antwort: (−8|−1). Falsch: (4|−1) entsteht, wenn man zuerst spiegelt (−2|3) und dann verschiebt, die Reihenfolge ist aber vorgegeben; '
      '(8|1) spiegelt an der x-Achse statt an der y-Achse (y wechselt das Vorzeichen); (8|−1) vergisst die Spiegelung.',
      'Führe die beiden Abbildungen genau in der genannten Reihenfolge aus und notiere nach jedem Schritt den Punkt.', KO, pos=3)])

# ============================================================ 7-taxi_leihrad
UE, AM, GU, GA = B('terme.aufstellen', 'uebersetzen'), B('terme.umformen', 'ausmultiplizieren'), B('gleichungen.linear', 'beide_seiten'), B('gleichungen.linear', 'sach')
schreibe(7, '7-taxi_leihrad', 'Taxi oder Leihrad',
 'Zum Ausflugsziel gibt es zwei Möglichkeiten: ein Taxi mit 4 € Grundgebühr und 1,50 € für jeden Kilometer oder ein Leihrad mit 10 € Grundgebühr und 0,50 € für jeden Kilometer. '
 'Du stellst Terme und Gleichungen auf und findest heraus, wann welches Angebot günstiger ist.', [UE, AM, GU, GA], [
 luecken('a', 'Das Taxi kostet 4 € Grundgebühr und 1,50 € je Kilometer. Gib die Kosten T in Euro für x Kilometer als Term an.', 'T = □ + □ · x', 'Trage zuerst die Grundgebühr, dann den Preis je Kilometer ein', [4, 1.5], ['4', '1.5'],
      'Die Grundgebühr wird einmal bezahlt (4), der Kilometerpreis für jeden der x Kilometer (1,5 · x). Antwort: T = 4 + 1,5 · x. Probe für x = 2: 4 + 1,5 · 2 = 7 €.',
      'Was bezahlst du einmal, und was bezahlst du für jeden Kilometer?', UE),
 luecken('b', 'Die Klasse fährt mit 3 Taxis dieselbe Strecke. Jedes Taxi kostet 4 + 1,5x Euro (Teil a). Schreibe die Gesamtkosten 3 · (4 + 1,5x) ohne Klammer.', 'Gesamtkosten = □ + □x', 'Trage zuerst die Zahl ohne x, dann die Zahl vor x ein', [12, 4.5], ['3 * 4', '3 * 1.5'],
      'Verteilungsgesetz: 3 · (4 + 1,5x) = 3 · 4 + 3 · 1,5x = 12 + 4,5x. Probe mit x = 2: 3 · 7 = 21 und 12 + 4,5 · 2 = 12 + 9 = 21.',
      'Multipliziere die 3 mit jedem Summanden in der Klammer.', AM),
 zahl('c', 'Taxi: 4 + 1,5x Euro, Leihrad: 10 + 0,5x Euro (x = Kilometer). Bei wie vielen Kilometern kosten beide gleich viel?', 6, '(10 - 4) / (1.5 - 0.5)',
      'Gegeben: T = 4 + 1,5x, R = 10 + 0,5x. Gesucht: x mit T = R. Ansatz: Gleichung 4 + 1,5x = 10 + 0,5x. Rechnung: −0,5x auf beiden Seiten: 4 + x = 10; −4: x = 6. '
      'Probe: Taxi 4 + 1,5 · 6 = 13; Rad 10 + 0,5 · 6 = 13. Antwort: Bei 6 Kilometern.',
      'Sammle die x auf einer Seite und die Zahlen auf der anderen. Rechne auf beiden Seiten dasselbe.', GU, einheit='km'),
 zahl('d', 'Du hast 25 € für das Taxi (Kosten 4 + 1,5x Euro). Wie viele Kilometer kannst du höchstens fahren?', 14, '(25 - 4) / 1.5',
      'Gegeben: Kosten 4 + 1,5x, Budget 25 €. Gesucht: x. Ansatz: Gleichung 4 + 1,5x = 25. Rechnung: 1,5x = 21; x = 21 : 1,5 = 14. Probe: 4 + 1,5 · 14 = 4 + 21 = 25. Antwort: Du kannst 14 Kilometer fahren.',
      'Stelle die Gleichung 4 + 1,5x = 25 auf und löse sie in zwei Schritten.', GA, einheit='km'),
 auswahl('e', 'Beide Angebote kosten bei 6 km gleich viel (Teil c). Für welche Strecken ist das Leihrad (10 + 0,5x) günstiger als das Taxi (4 + 1,5x)?',
      'Für Strecken über 6 km: Ab dort kostet jeder weitere Kilometer beim Taxi 1 € mehr als beim Leihrad', ['Für Strecken unter 6 km, weil das Leihrad den kleineren Preis je Kilometer hat', 'Für jede Strecke, weil 0,50 € je Kilometer weniger ist als 1,50 € je Kilometer'],
      'Gegeben: Gleichstand bei 6 km, Taxi 4 + 1,5x, Rad 10 + 0,5x. Gesucht: Bereich, in dem das Rad günstiger ist. Ansatz: Gleichstand bei 6 km nutzen und fragen, wie sich der Abstand der Preise pro Kilometer ändert. '
      'Rechnung: Bei 6 km sind beide gleich teuer. Jeder weitere Kilometer kostet beim Taxi 1 € mehr (1,50 € − 0,50 €). Deshalb ist das Rad genau für Strecken über 6 km günstiger. '
      'Antwort: Über 6 km. Falsch: „unter 6 km“ vertauscht die Bereiche, denn vor dem Gleichstand ist die höhere Grundgebühr des Rads (6 € mehr) noch nicht ausgeglichen; '
      '„für jede Strecke“ vergisst diese höhere Grundgebühr von 10 €.',
      'Bei welcher Strecke sind beide gleich teuer, und was ändert sich danach mit jedem weiteren Kilometer?', GU, pos=1)])

# ============================================================ 7-sportfest
MD, QU, MT, RHF = B('daten.boxplot', 'median'), B('daten.boxplot', 'quartile'), B('daten.kennwerte', 'mittel_tabelle'), B('daten.darstellen', 'relative_haeufigkeit')
schreibe(7, '7-sportfest', 'Sportfest-Auswertung',
 'Beim Sportfest laufen die Klassen 7a und 7b die 60 Meter. Alle Zeiten werden notiert. Du wertest sie aus und entscheidest, welche Klasse gemessen am Median schneller war.', [MD, QU, MT, RHF], [
 zahl('a', 'Die 9 Läuferinnen und Läufer der 7a brauchen (in Sekunden): 9,2; 9,5; 9,8; 10,0; 10,3; 10,5; 10,8; 11,2; 11,6. Die Zeiten sind schon der Größe nach geordnet. Wie groß ist der Median?', 10.3, '10.3',
      'Gegeben: 9 geordnete Werte. Gesucht: Median. Ansatz: bei 9 Werten der mittlere Wert, das ist der (9 + 1) : 2 = 5. Wert. Rechnung: 9,2; 9,5; 9,8; 10,0; 10,3 → der 5. Wert ist 10,3. Antwort: Der Median beträgt 10,3 s (vier Werte sind kleiner, vier größer).',
      'Bei ungerader Anzahl ist der Median der Wert genau in der Mitte der geordneten Liste.', MD, einheit='s'),
 luecken('b', 'Die geordneten Zeiten der 7a: 9,2; 9,5; 9,8; 10,0; 10,3; 10,5; 10,8; 11,2; 11,6 (Median 10,3 s, Teil a). Bestimme das untere Quartil Q1 und das obere Quartil Q3. Die Zeit des Medians wird dabei nicht mitgezählt.', 'Q1 = □ s, Q3 = □ s', 'Trage zuerst Q1, dann Q3 ein', [9.65, 11], ['(9.5 + 9.8) / 2', '(10.8 + 11.2) / 2'],
      'Untere Hälfte (vier Werte): 9,2; 9,5; 9,8; 10,0. Ihr Median ist der Mittelwert der beiden mittleren Werte: (9,5 + 9,8) : 2 = 19,3 : 2 = 9,65. Obere Hälfte: 10,5; 10,8; 11,2; 11,6, Median (10,8 + 11,2) : 2 = 22 : 2 = 11. '
      'Antwort: Q1 = 9,65 s und Q3 = 11 s.',
      'Q1 ist der Median der unteren, Q3 der Median der oberen Hälfte. Bei vier Werten mittelst du die beiden mittleren.', QU),
 zahl('c', 'Die Klasse 7b hat folgende Zeiten: 9,8 s (2 Kinder), 10,2 s (4 Kinder), 10,6 s (3 Kinder) und 11,2 s (1 Kind). Wie groß ist der Mittelwert der Zeiten?', 10.34, '(2 * 9.8 + 4 * 10.2 + 3 * 10.6 + 1 * 11.2) / 10',
      'Gegeben: Häufigkeitstabelle mit 2 + 4 + 3 + 1 = 10 Kindern. Gesucht: Mittelwert. Ansatz: jede Zeit mal ihre Häufigkeit, Summe durch die Kinderzahl. Rechnung: 2 · 9,8 = 19,6; 4 · 10,2 = 40,8; 3 · 10,6 = 31,8; 1 · 11,2 = 11,2; '
      '19,6 + 40,8 + 31,8 + 11,2 = 103,4; 103,4 : 10 = 10,34. Antwort: Der Mittelwert beträgt 10,34 s.',
      'Multipliziere jede Zeit mit ihrer Häufigkeit, addiere und teile durch 10.', MT, einheit='s'),
 zahl('d', 'Von den 10 Kindern der 7b (Teil c) sind 2 Kinder in 9,8 s, 4 Kinder in 10,2 s, 3 Kinder in 10,6 s und 1 Kind in 11,2 s gelaufen. Wie viel Prozent der Klasse sind schneller als 10,5 s?', 60, '(2 + 4) / 10 * 100',
      'Gegeben: Häufigkeiten 2, 4, 3, 1 (zusammen 10 Kinder). Gesucht: Anteil derer mit Zeit unter 10,5 s in Prozent. Ansatz: Häufigkeiten bei 9,8 s und 10,2 s addieren, durch 10 teilen. Rechnung: 2 + 4 = 6; 6 : 10 = 0,6 = 60 %. Antwort: 60 % der Klasse.',
      'Welche Zeiten sind kleiner als 10,5 s? Addiere die Zahl der Kinder dazu.', RHF, einheit='%'),
 auswahl('e', 'Median der Klasse 7a: 10,3 s (Teil a). Die geordneten Zeiten der 7b sind 9,8; 9,8; 10,2; 10,2; 10,2; 10,2; 10,6; 10,6; 10,6; 11,2. Welche Klasse war gemessen am Median schneller?',
      'Klasse 7b: Ihr Median 10,2 s (Mittel aus 5. und 6. Wert) ist kleiner als 10,3 s', ['Klasse 7a: Ihre Bestzeit 9,2 s ist besser als die Bestzeit 9,8 s der 7b', 'Klasse 7a: Ihr Median 10,3 s ist größer als 10,2 s, also besser'],
      'Gegeben: 7a-Median 10,3 s; 7b-Zeiten (10 Werte). Gesucht: Welche Klasse ist gemessen am Median schneller? Ansatz: Median der 7b bestimmen, bei gerader Anzahl Mittel der beiden mittleren Werte. Rechnung: 5. Wert 10,2; 6. Wert 10,2; (10,2 + 10,2) : 2 = 10,2. '
      '10,2 < 10,3. Antwort: Die 7b war gemessen am Median schneller (10,2 s). Falsch: Die Bestzeit sagt nur etwas über ein Kind, nicht über die Klasse; beim Laufen ist eine kleinere Zeit besser, „größer ist besser“ gilt hier nicht.',
      'Berechne den Median der 7b. Bei Laufzeiten ist die kleinere Zahl die bessere.', MD, pos=0)])

# ============================================================ 7-treffpunkt
MS, PF, TH, UI = B('abbildungen.kongruenz', 'mittelsenkrechte'), B('geometrie.konstruktion', 'planfigur'), B('geometrie.kreis', 'thales'), B('geometrie.kreis', 'umkreis_inkreis')
schreibe(7, '7-treffpunkt', 'Treffpunkt im Park',
 'Im Park stehen drei Bänke A, B und C. Die Bänke A und B sind 8 m voneinander entfernt, die Bänke A und C 6 m, und bei A bilden die Wege einen rechten Winkel. '
 'Der Parkwart sucht einen Treffpunkt, der von allen drei Bänken gleich weit entfernt ist.', [MS, PF, TH, UI], [
 zahl('a', 'Die Bänke A und B sind 8 m voneinander entfernt. Alle Punkte, die von A und B gleich weit entfernt sind, liegen auf der Mittelsenkrechten von AB. Wie weit ist von A aus der Punkt entfernt, an dem die Mittelsenkrechte die Strecke AB schneidet?', 4, '8 / 2',
      'Gegeben: AB = 8 m. Gesucht: Abstand von A bis zum Schnittpunkt der Mittelsenkrechten mit AB. Ansatz: Die Mittelsenkrechte geht durch den Mittelpunkt der Strecke. Rechnung: 8 m : 2 = 4 m. Antwort: 4 m.',
      'Die Mittelsenkrechte steht senkrecht auf der Strecke und halbiert sie.', MS, einheit='m'),
 zahl('b', 'Planfigur: Das Dreieck ABC hat bei A einen rechten Winkel (AB = 8 m, AC = 6 m). Bei A sind es 90°, bei C rund 53°. Wie groß ist β bei B ungefähr? Gib ganze Grad an.', 37, '180 - 90 - 53',
      'Gegeben: α = 90°, γ ≈ 53°. Gesucht: β in ganzen Grad. Ansatz: Die Winkelsumme im Dreieck beträgt 180°. Rechnung: 90° + 53° = 143°; 180° − 143° = 37°. Antwort: β ≈ 37°. (Gegenprobe: Die kürzere Kathete AC liegt gegenüber von B, also ist der Winkel bei B der kleinere.)',
      'Zeichne eine Planfigur und beschrifte die Winkel. Die drei Winkel eines Dreiecks ergeben zusammen 180°.', PF, einheit='°'),
 zahl('c', 'Bei A ist ein rechter Winkel. Nach der Umkehrung des Satzes von Thales liegt A deshalb auf dem Kreis, dessen Durchmesser die Strecke BC ist. Die Strecke BC ist 10 m lang. Wie groß ist der Radius dieses Thaleskreises?', 5, '10 / 2',
      'Gegeben: rechter Winkel bei A, BC = 10 m. Gesucht: Radius des Thaleskreises. Ansatz: Nach der Umkehrung des Satzes von Thales ist BC der Durchmesser, der Radius die Hälfte. Rechnung: 10 m : 2 = 5 m. Antwort: Der Radius beträgt 5 m.',
      'Die Hypotenuse BC ist der Durchmesser des Thaleskreises, der Radius ist halb so lang.', TH, einheit='m'),
 zahl('d', 'Der Thaleskreis (Radius 5 m, Teil c) ist zugleich der Umkreis des Dreiecks ABC. Um ihn wird ein Absperrband gelegt. Wie lang ist das Band (Umfang)? Nutze U = 2 · π · r und rechne mit π ≈ 3,14.', 31.4, '2 * 3.14 * 5',
      'Gegeben: Radius r = 5 m, π ≈ 3,14. Gesucht: Umfang des Umkreises. Ansatz: U = 2 · π · r. Rechnung: 2 · 3,14 = 6,28; 6,28 · 5 = 31,4. Antwort: Das Band ist etwa 31,4 m lang.',
      'Der Umfang eines Kreises ist 2 mal π mal Radius.', UI, einheit='m'),
 auswahl('e', 'Der Treffpunkt M soll von den drei Bänken A, B und C gleich weit entfernt sein (rechter Winkel bei A, BC = 10 m). Wo liegt M?',
      'In der Mitte von BC, 5 m von jeder Bank: M ist der Mittelpunkt des Umkreises (Schnittpunkt der Mittelsenkrechten)', ['Im Schnittpunkt der Winkelhalbierenden, weil dort der Abstand zu den Seiten gleich ist', 'In der Mitte von AC, 3 m von A entfernt'],
      'Gegeben: rechtwinkliges Dreieck, Thaleskreis über BC mit Radius 5 m. Gesucht: Punkt mit gleichem Abstand zu A, B und C. Ansatz: Das ist der Umkreismittelpunkt, der Schnittpunkt der Mittelsenkrechten. '
      'Im rechtwinkligen Dreieck liegt er nach der Umkehrung des Satzes von Thales in der Mitte der Hypotenuse BC. Rechnung: MB = MC = 10 : 2 = 5 m, und MA ist ebenfalls der Radius 5 m. Antwort: M liegt in der Mitte von BC. '
      'Falsch: Der Schnittpunkt der Winkelhalbierenden ist der Inkreismittelpunkt (gleicher Abstand zu den Seiten, nicht zu den Ecken); die Mitte von AC hat nur zu A und C gleichen Abstand (3 m), aber zu B nicht.',
      'Gleicher Abstand zu den Ecken: Wo schneiden sich die Mittelsenkrechten? Im rechtwinkligen Dreieck hilft die Umkehrung des Satzes von Thales.', UI, pos=0)])
