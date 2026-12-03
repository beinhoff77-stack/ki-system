"""Änderungen daten.darstellen nach Werkstatt-Urteil 1368 (einmalig ausführen)."""
from alt4_anwenden import *

# Test relative_haeufigkeit neu: aus Anteil und Anzahl die Gesamtzahl schließen, dann zwei Gruppen zusammen
blk(D, "Bei 80 Würfen fiel die Sechs 10-mal. Wie viele Sechsen wären es bei 200 Würfen", '''
B.zahl("relative_haeufigkeit", "test", 3, "umkehr", "umkehren",
       "9 Kinder einer Klasse spielen Fußball, das sind 30 % der Klasse. 6 Kinder spielen Tennis, keins davon auch Fußball. Wie viel Prozent der Klasse spielen Fußball oder Tennis?",
       50, "(9 + 6) : (9 : 0,3) · 100",
       [(36, "30 + 6", "die 6 Kinder als 6 % zu den 30 % addiert"),
        (15, "9 + 6", "die Zahl der Kinder als Prozentzahl angegeben"),
        (20, "6 : (9 : 0,3) · 100", "nur den Anteil der Tennisspieler angegeben")],
       "Anteil = Anzahl : Gesamtzahl. Aus 9 : Gesamtzahl = 0,3 folgt: Die Klasse hat 9 : 0,3 = 30 Kinder (9 Kinder sind 30 %, also 3 Kinder 10 %). Fußball oder Tennis: 9 + 6 = 15 Kinder. 15 : 30 = 0,5 = 50 %.", einheit="%")
''')
idee(29, "umkehr|Anteil und Anzahl gegeben, Gesamtzahl erschließen, zwei Gruppen zusammen")
gx(29, "F(9 + 6, F(9) / F(3, 10)) * 100")

# 037: Einleitung, kürzere Zeilen
ers(D, '"Zeile 1: In einem Säulendiagramm (Achse beginnt bei 0) steht 1 cm für 6 Kinder.\\nZeile 2: Die Säule für „Rad“ ist 5,5 cm hoch, die Säule für „Bus“ ist 2 cm hoch.\\nZeile 3: Mit dem Rad fahren also 5,5 − 2 = 3,5 Kinder mehr als mit dem Bus.\\nZeile 4: Das sind nicht viele Kinder mehr. "',
    '"Kinder kommen mit dem Rad oder dem Bus zur Schule.\\nZeile 1: Im Säulendiagramm (Achse ab 0) steht 1 cm für 6 Kinder.\\nZeile 2: Die Säule „Rad“ ist 5,5 cm, die Säule „Bus“ 2 cm hoch.\\nZeile 3: Mit dem Rad fahren 5,5 − 2 = 3,5 Kinder mehr.\\nZeile 4: Das sind nicht viele Kinder mehr. "')
# 046: Prozentpunkte erklären
ers(D, '"Der Anteil der Kinder, die im Verein Fußball spielen, stieg von 20 % auf 30 %.\\nZeile 1: Der Anteil ist um 10 gestiegen, denn 30 − 20 = 10.\\nZeile 2: Der Anteil ist also um 10 % seines alten Werts gestiegen.\\nZeile 3: Der Verein darf werben: „Nur 10 % mehr Fußballer.“\\nZeile 4: Das klingt nach wenig. "',
    '"Der Anteil der Fußballspieler im Verein stieg von 20 % auf 30 %. „10 Prozentpunkte“ heißt: Die Prozentzahl wurde um 10 größer.\\nZeile 1: Der Anteil ist um 10 Prozentpunkte gestiegen.\\nZeile 2: Der Anteil ist also um 10 % seines alten Werts gestiegen.\\nZeile 3: Der Verein wirbt: „Nur 10 % mehr Fußballer.“\\nZeile 4: Das klingt nach wenig. "')
ers(D, '"Zeile 2 ist falsch: Der Anteil steigt um 10 von 20,', '"Zeile 1 ist richtig: 30 − 20 = 10 Prozentpunkte. Zeile 2 ist falsch: Der Anteil steigt um 10 von 20,')
# Rechenwege für die Korrektur
ers(D, '"Im neuen Diagramm ist die Säule für 18 Kinder 9 cm hoch, also steht 1 cm für 18 : 9 = 2 Kinder. Die Säule für 30 Kinder ist 30 : 2 = 15 cm hoch."',
    '"Im neuen Diagramm ist die Säule für 18 Kinder 9 cm hoch, also steht 1 cm für 18 : 9 = 2 Kinder. Die Säule für 30 Kinder ist 30 : 2 = 15 cm hoch. Zweiter Weg: 30 Kinder sind 30 : 18 mal so viele wie 18 Kinder, also ist die Säule 30 · 9 : 18 = 15 cm hoch."')
ers(D, 'Die Säulen sehen aus, als hätte sich die Zahl um die Hälfte erhöht.")',
    'Bezugswert ist der Mai mit 5 000 Besuchern: 200 : 5 000 = 4 %, nicht durch den Juni-Wert teilen. Die Säulen sehen aus, als hätte sich die Zahl um die Hälfte erhöht.")')
