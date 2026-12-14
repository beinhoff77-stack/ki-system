#!/usr/bin/env python3
"""Expedition „Preisentwicklung“ (Klasse 7): Rabatt/Aufschlag · mehrere Änderungen · zurück zum Grundwert · Zinssatz.
Aufruf: python3 -I inhalte/generatoren/expedition_preisentwicklung.py → inhalte/expeditionen/7-preisentwicklung.json"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _exp7 import B, Fr, auswahl, luecken, schreibe, zahl  # noqa: E402

PREIS = Fr(480)
a = PREIS * Fr(11, 10)            # +10 % im Frühjahr
assert a == Fr(528)
b = a * Fr(4, 5)                  # -20 % im Sommer
assert b == Fr('422.4')
c_alt = Fr(330) / Fr(11, 10)      # Grundwert aus 110 %
assert c_alt == 300
d = Fr(9) / Fr(300) * 100         # Zinssatz
assert d == 3
assert Fr(11, 10) * Fr(9, 10) == Fr(99, 100)
assert Fr(11, 10) * Fr(4, 5) * 100 == 88

RA, ME, ZU, ZI = (B('bruch.prozent', 'rabatt_aufschlag'), B('bruch.prozent_grundwert', 'mehrfach'),
                  B('bruch.prozent_grundwert', 'zurueck'), B('finanzen.zinsen', 'zinssatz'))

schreibe({
    'schluessel': '7-preisentwicklung', 'titel': 'Preisentwicklung',
    'einleitung': 'Du sparst auf ein Fahrrad. Im Laden kostet es 480 €. Doch Preise bleiben nicht das ganze Jahr gleich, '
                  'und auch dein Erspartes auf dem Konto verändert sich. Du rechnest nach, was wirklich passiert.',
    'voraussetzungen': [ZU, ME, RA, ZI],
    'teile': [
        zahl('a', 'Im Frühjahr wird dein Wunschfahrrad um 10 % teurer. Vorher kostete es 480 €. Was kostet es jetzt?',
             a, '480 * 1.1',
             'Gegeben: alter Preis 480 €, Aufschlag 10 %. Gesucht: neuer Preis. Ansatz: neuer Preis = 110 % vom alten Preis = 480 · 1,1. Rechnung: 480 · 1,1 = 528. '
             'Antwort: Das Fahrrad kostet jetzt 528 €.',
             '10 % mehr bedeutet: 110 % des alten Preises, also mal 1,1.', RA, einheit='€'),
        luecken('b', 'Im Sommer gibt es auf den Preis von 528 € einen Rabatt von 20 %. Wie viel Prozent des Preises von 480 € zahlst du dann insgesamt? Rechne in zwei Schritten: '
                     'Der Preis im Frühjahr ist ein Anteil des alten Preises, der Preis im Sommer ein Anteil des Frühjahrspreises.',
                'Frühjahr: □ % des alten Preises. Sommer: □ % des Frühjahrspreises. Zusammen: □ % von 480 €.',
                'Trage drei ganze Zahlen ein, in dieser Reihenfolge: Prozentsatz Frühjahr, Prozentsatz Sommer, Prozentsatz insgesamt', [110, 80, 88],
                ['100 + 10', '100 - 20', '(100 + 10) * (100 - 20) / 100'],
                'Plus 10 % bedeutet 110 % des alten Preises, minus 20 % bedeutet 80 % des Preises davor. Der Rabatt bezieht sich auf den schon erhöhten Preis, deshalb werden die Anteile '
                'multipliziert: 1,1 · 0,8 = 0,88, also 88 % von 480 € (das sind 422,40 €). Die Prozentsätze dürfen nicht einfach addiert werden: +10 und −20 wären −10 %, das stimmt nicht.',
                'Zuschlag: 100 % plus Prozentsatz. Rabatt: 100 % minus Prozentsatz. Für den Gesamtanteil multiplizierst du die beiden Anteile.', ME),
        zahl('c', 'Dein Freund spart auf ein anderes Fahrrad. Das wurde um 10 % teurer und kostet jetzt 330 €. Was hat es vor der Preiserhöhung gekostet?',
             c_alt, '330 / 1.1',
             'Gegeben: neuer Preis 330 €, das sind 110 % des alten Preises. Gesucht: alter Preis (Grundwert). Ansatz: alter Preis = 330 : 1,1. Rechnung: 330 : 1,1 = 300. '
             'Antwort: Es kostete vorher 300 €. Probe: 300 · 1,1 = 330.',
             'Die 330 € sind 110 %, nicht 100 %. Du suchst die 100 %.', ZU, einheit='€'),
        zahl('d', 'Dein Freund hätte die 300 € aus Teil c vor einem Jahr aufs Sparbuch legen können. Dort hätte er nach einem Jahr 9 € Zinsen bekommen. Wie hoch ist der Zinssatz pro Jahr? Gib ihn in Prozent an.',
             d, '9 / 300 * 100',
             'Gegeben: Kapital 300 € (der frühere Preis aus Teil c), Zinsen 9 € in einem Jahr. Gesucht: Zinssatz in Prozent. Ansatz: Zinssatz = Zinsen : Kapital. Rechnung: 9 : 300 = 0,03 = 3 %. '
             'Antwort: Der Zinssatz beträgt 3 %. Zum Vergleich: Mit den Zinsen hätte er 309 €, das reicht noch nicht für den neuen Preis von 330 €.',
             'Zinssatz = Zinsen geteilt durch Kapital, dann als Prozent schreiben. Das Kapital kennst du aus Teil c.', ZI, einheit='%'),
        auswahl('e', 'Ein Laden wirbt: „Erst 10 % teurer, dann 10 % Rabatt – am Ende kostet es wieder so viel wie am Anfang!“ Stimmt das?',
                'Nein, du zahlst 1 % weniger als am Anfang, denn 1,1 · 0,9 = 0,99.',
                ['Ja, +10 % und −10 % heben sich auf.', 'Nein, du zahlst 1 % mehr als am Anfang, denn 1,1 · 0,9 = 1,01.', 'Nein, du zahlst 10 % weniger als am Anfang, denn nur der Rabatt zählt.'],
                'Beide Änderungen verwenden verschiedene Grundwerte: Der Aufschlag bezieht sich auf den alten Preis, der Rabatt auf den schon erhöhten Preis. Gesamtfaktor 1,1 · 0,9 = 0,99, '
                'also 99 % vom Anfangspreis, das ist 1 % weniger. Beispiel: 100 € → 110 € → 99 €. Falsch: „heben sich auf“ addiert die Prozente (+10 − 10 = 0); 1,01 ist ein Rechenfehler; '
                '„10 % weniger“ vergisst den Aufschlag.',
                'Probiere es mit 100 € aus: erst plus 10 %, dann vom neuen Preis minus 10 %.', ME, pos=1),
    ],
})
