#!/usr/bin/env python3
"""Expedition „Pflasterplatz“ (Klasse 7): Winkelsumme Dreieck · Vieleck · zusammengesetzte Fläche · Zuschlag und Rabatt.
Aufruf: python3 -I inhalte/generatoren/expedition_pflasterplatz.py → inhalte/expeditionen/7-pflasterplatz.json"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _exp7 import B, Fr, auswahl, luecken, schreibe, zahl  # noqa: E402

n = 6
mitte = Fr(360, n)
assert mitte == 60
a = (180 - mitte) / 2
assert a == 60
dreiecke, summe = n - 2, (n - 2) * 180
assert (dreiecke, summe) == (4, 720)
flaeche = n * Fr(4) * Fr('3.5') / 2
assert flaeche == 42
preis = flaeche * Fr('1.1') * 40 * Fr('0.85')
assert preis == Fr('1570.8')
innen8 = Fr((8 - 2) * 180, 8)
assert innen8 == 135 and Fr(360, 8) == 45 and 6 * 180 == 1080 and Fr(4 * 180, 6) == 120

IW, VI, ZS, RA = (B('geometrie.winkelsaetze', 'innenwinkelsumme'), B('geometrie.winkelsaetze', 'vieleck'),
                  B('messen.flaechen_vielecke', 'zusammengesetzt'), B('bruch.prozent', 'rabatt_aufschlag'))

schreibe({
    'schluessel': '7-pflasterplatz', 'titel': 'Pflasterplatz',
    'einleitung': 'Im Park soll ein neuer Platz entstehen. Er hat die Form eines regelmäßigen Sechsecks und wird in sechs gleiche Dreiecke geteilt, '
                  'die alle in der Mitte des Platzes zusammenstoßen. Du hilfst der Planerin bei den Winkeln, der Fläche und den Kosten.',
    'voraussetzungen': [IW, VI, ZS, RA],
    'teile': [
        zahl('a', 'Die sechs gleichen Dreiecke füllen den vollen Winkel in der Mitte aus. Jedes Dreieck hat dort einen Winkel von 60°. Die beiden anderen Winkel eines Dreiecks sind gleich groß. '
                  'Wie groß ist einer dieser beiden Winkel?',
             a, '(180 - 60) / 2',
             'Gegeben: Mittenwinkel 60°, die beiden anderen Winkel sind gleich. Gesucht: einer dieser Winkel. Ansatz: Winkelsumme im Dreieck 180°. Rechnung: 180° − 60° = 120°; 120° : 2 = 60°. '
             'Antwort: Jeder der beiden Winkel ist 60° groß, das Dreieck ist gleichseitig.',
             'Die drei Winkel eines Dreiecks ergeben zusammen 180°.', IW, einheit='°'),
        luecken('b', 'Zum Vergleich ein Blick auf das Sechseck allein, ohne den Mittelpunkt: Zeichne von einer Ecke aus die drei Diagonalen zu den Ecken, die nicht neben dieser Ecke liegen. '
                     'Das Sechseck wird dadurch in Dreiecke zerlegt.',
                'Von einer Ecke aus entstehen □ Dreiecke. Die Innenwinkelsumme beträgt □°.', 'Trage zuerst die Anzahl der Dreiecke ein, dann die Winkelsumme in Grad', [4, 720], ['4', '720'],
                'Von einer Ecke aus gibt es zu den nicht benachbarten Ecken drei Diagonalen; sie zerlegen das Sechseck in 4 Dreiecke (allgemein n − 2 Dreiecke). Jedes Dreieck hat 180°: 4 · 180° = 720°. '
                'Gegenprobe mit den sechs Dreiecken aus Teil a: 6 · 180° = 1 080°; davon gehören 360° zum vollen Winkel in der Mitte, bleibt 1 080° − 360° = 720°.',
                'Ein Dreieck hat die Winkelsumme 180°. Zähle die Dreiecke in deiner Zerlegung.', VI),
        zahl('c', 'Zurück zu den sechs Dreiecken um den Mittelpunkt: Jedes der sechs Dreiecke hat eine Grundseite von 4 m und eine Höhe von 3,5 m (auf eine Nachkommastelle gerundet, rechne mit diesem Wert). '
                  'Wie groß ist die Fläche des ganzen Platzes?',
             flaeche, '6 * (4 * 3.5 / 2)',
             'Gegeben: 6 gleiche Dreiecke, Grundseite 4 m, Höhe 3,5 m. Gesucht: Fläche des Platzes. Ansatz: Platz = 6 Dreiecke, Dreieck = Grundseite · Höhe : 2. '
             'Rechnung: 4 · 3,5 : 2 = 7; 6 · 7 = 42. Antwort: Der Platz hat 42 m².',
             'Berechne zuerst ein Dreieck, dann das Ganze.', ZS, einheit='m²'),
        zahl('d', 'Das Pflaster kostet 40 € pro Quadratmeter. Wegen Verschnitt wird 10 % mehr bestellt als die Fläche von 42 m². '
                  'Auf den gesamten Preis gibt es 15 % Rabatt. Was kostet das Pflaster? Runde auf Cent.',
             preis, '42 * 1.1 * 40 * 0.85',
             'Gegeben: 42 m², 10 % Verschnitt, 40 € je m², 15 % Rabatt auf den Gesamtpreis. Gesucht: Preis. Ansatz: bestellte Fläche · Preis je m² · 0,85. '
             'Rechnung: 42 · 1,1 = 46,2 m²; 46,2 · 40 = 1 848 €; 1 848 · 0,85 = 1 570,80. Antwort: Das Pflaster kostet 1 570,80 €.',
             'Zuschlag: mal 1,1. Rabatt: mal 0,85. Beides hintereinander.', RA, einheit='€'),
        auswahl('e', 'Ein zweiter Platz hat die Form eines regelmäßigen Achtecks. Wie groß ist ein Innenwinkel des Achtecks?',
                '135°', ['45°', '1 080°', '120°'],
                'Winkelsumme im Achteck: (8 − 2) · 180° = 1 080°. Alle 8 Innenwinkel sind gleich: 1 080° : 8 = 135°. '
                'Falsch: 45° ist 360° : 8, der Winkel in der Mitte, kein Innenwinkel; 1 080° ist die ganze Winkelsumme, nicht ein Winkel; 120° ist der Innenwinkel im Sechseck.',
                'Erst die Winkelsumme bestimmen, dann durch die Zahl der Ecken teilen.', VI, pos=2),
    ],
})
