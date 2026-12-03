"""Ersetzt die nach zwei Blindläufen weiter schwer lesbaren Aufgaben durch kurze Aufgaben mit einer Idee."""
import re
NEU = {}
# ---------------- formeln ----------------
NEU[("e_formeln.py", 127)] = '''B.zahl("zwei_schritte", "test", 3, "transfer", None,
       "Für Taxifahrten gilt K = G + p · s (K Kosten in €, G Grundgebühr 6 €, p Preis 4 € für 1 km, s Strecke in km). Wie viele ganze km kann man höchstens fahren, wenn man höchstens 53 € zahlen will?",
       11, "(53 − 6) : 4 abgerundet",
       [(12, "aufrunden von 47 : 4", "47 : 4 = 11,75 aufgerundet statt abgerundet; mit 12 km kostet die Fahrt 54 €"),
        (47, "53 − 6", "nur die Grundgebühr abgezogen und nicht durch 4 geteilt"),
        (13, "53 : 4 abgerundet", "die Grundgebühr nicht abgezogen: 53 : 4 = 13,25")],
       "Grenzfall: 53 = 6 + 4 · s. Erst 6 abziehen: 47 = 4 · s. Dann durch 4 teilen: s = 11,75. Ganze Kilometer: 11. Probe: 6 + 4 · 11 = 50 und 6 + 4 · 12 = 54, das ist mehr als 53 €.",
       einheit="km")["idee"] = "grenze|Höchstzahl aus einer Gleichung bestimmen und abrunden"
'''
NEU[("e_formeln.py", 132)] = '''B.zahl("einsetzen", "test", 3, "transfer", "anwenden",
       "Es gilt v = s : t (v in km/h, s in km, t in h). Eine Radfahrerin fährt 12 km in 30 Minuten. Wie groß ist v?",
       24, "12 : (30 : 60)",
       [(0.4, "12 : 30", "die 30 Minuten als 30 Stunden eingesetzt"),
        (360, "12 · 30", "mit 30 Minuten malgenommen statt durch die Zeit in Stunden zu teilen"),
        (42, "12 + 30", "Strecke und Zeit addiert")],
       "Die Zeit muss in Stunden stehen: 30 Minuten sind 0,5 h. Dann ist v = 12 : 0,5 = 24 km/h. Probe: 24 km/h · 0,5 h = 12 km.",
       einheit="km/h")["idee"] = "einheiten|Minuten vor dem Einsetzen in Stunden umrechnen"
'''
NEU[("e_formeln.py", 133)] = '''B.luecken("einsetzen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Für ein Rechteck gilt A = a · b (A Fläche in cm², a und b Seiten in cm). Ein Kind berechnet b für A = 48 cm² und a = 6 cm.\\n" +
          "Zeile 1: Umgestellt gilt b = A − a.\\nZeile 2: Einsetzen: b = 48 − 6.\\nZeile 3: Also ist b = 42 cm.\\n" + ZF + "wie lang ist b richtig?",
          "Fehler in Zeile □, richtig: b = □ cm", [1, 8], ["1", "48 : 6"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche Ergebnis 42 steht; der Fehler steckt aber schon in Zeile 1"),
           (2, 42, "48 − 6", "mit der falschen Umstellung weitergerechnet"),
           (2, 288, "48 · 6", "die Fläche mit der Seite malgenommen statt durch sie geteilt")],
          "Zeile 1 ist falsch: Die Umkehrung des Malnehmens mit a ist das Teilen durch a, also b = A : a. Mit Zahlen: b = 48 : 6 = 8. Probe: 6 · 8 = 48.")["idee"] = "fehler|Fehler-Detektiv: beim Umstellen minus statt geteilt"
'''
NEU[("e_formeln.py", 135)] = '''B.auswahl("einsetzen", "sicherung", 2, "begruenden", None,
          "Aus v = s : t soll s berechnet werden. Welche Umstellung stimmt?",
          ["s = v · t, denn die Umkehrung des Teilens durch t ist das Malnehmen mit t.",
           "s = v : t, denn man teilt beide Seiten der Formel durch t.",
           "s = t : v, denn s und v tauschen einfach die Plätze.",
           "s = v − t, denn die Umkehrung von : t ist − t."],
          0,
          {1: ("beide Seiten durch t geteilt, obwohl s schon durch t geteilt wird", "60 : 2 : 2"),
           2: "die Plätze von s und v getauscht, ohne die Rechenart zu beachten",
           3: ("das Teilen durch t mit Minus t rückgängig gemacht", "30 − 2")},
          "In v = s : t wird s durch t geteilt. Die Umkehrung des Teilens ist das Malnehmen: s = v · t. Probe: s = 60 km und t = 2 h ergeben v = 30 km/h, und 30 · 2 = 60.")["idee"] = "umkehr|Teilen wird beim Umstellen zum Malnehmen"
'''
# ---------------- ganz ----------------
NEU[("e_ganz.py", 140)] = '''B.auswahl("deuten", "sicherung", 3, "begruenden", None,
          "Zwei Konten haben die Kontostände −8 € und −3 €. Welches Konto hat mehr Schulden?",
          ["Das Konto mit −8 €, denn es hat 8 € Schulden und das andere nur 3 €.",
           "Das Konto mit −3 €, denn 3 ist kleiner als 8.",
           "Beide gleich viel, denn bei beiden steht ein Minus.",
           "Das Konto mit −3 €, denn die Schulden wachsen mit der Zahl."],
          0,
          {1: "nur auf die Zahlen 3 und 8 geachtet und das Minus als Schulden nicht beachtet",
           2: "das Minus für das einzig Wichtige gehalten",
           3: "gedacht, die größere Zahl bedeute größere Schulden, obwohl −3 die kleineren Schulden sind"},
          "Ein Minus bedeutet hier Schulden. −8 € sind 8 € Schulden, −3 € sind 3 € Schulden. 8 € Schulden sind mehr als 3 € Schulden.")["idee"] = "vergleich|Schulden zweier Konten vergleichen"
'''
NEU[("e_ganz.py", 142)] = '''B.luecken("ordnen", "test", 3, "transfer", None,
          "Die Zahlen −4, 0, −9, 3 und −1 sollen von der kleinsten zur größten Zahl geordnet werden.",
          "□ < □ < □ < □ < □", [-9, -4, -1, 0, 3], ["0 − 9", "0 − 4", "0 − 1", "0", "3"],
          [(1, 0, "0", "nach dem Abstand zur 0 geordnet: die 0 steht dann ganz links"),
           (1, -4, "0 − 4", "die Zahl −9 übersehen und mit −4 begonnen"),
           (5, -9, "0 − 9", "nach dem Abstand zur 0 geordnet: −9 steht dann ganz rechts")],
          "Negative Zahlen sind kleiner als 0, und von zwei negativen Zahlen ist die mit dem größeren Abstand zur 0 kleiner. Also −9 < −4 < −1, dann die 0, dann die 3.")["idee"] = "transitivitaet|Zahlen mit verschiedenen Vorzeichen ordnen"
'''
NEU[("e_ganz.py", 155)] = '''B.auswahl("umkehraufgabe", "sicherung", 3, "umkehr", None,
          "Welche dieser Gleichungen hat die Lösung x = −4? Setze −4 für x ein.",
          ["x + 6 = 2", "x − 6 = 2", "x + 6 = −2", "x − 6 = −2"],
          0,
          {1: ("als Lösung x = 8 erhalten: 2 + 6 = 8", "2 + 6"),
           2: ("als Lösung x = −8 erhalten: −2 − 6 = −8", "(0 − 2) − 6"),
           3: ("als Lösung x = 4 erhalten: −2 + 6 = 4", "(0 − 2) + 6")},
          "Probe mit x = −4: (−4) + 6 = 2, das passt zur ersten Gleichung. Bei den anderen ergibt die Probe nicht die rechte Seite: (−4) − 6 = −10 statt 2, (−4) + 6 = 2 statt −2 und (−4) − 6 = −10 statt −2.")["idee"] = "probe|Gleichung zur gegebenen Lösung finden"
'''
NEU[("e_ganz.py", 157)] = '''B.zahl("sach", "test", 3, "transfer", "anwenden",
       "Mittags zeigt das Thermometer 6 °C. Bis Mitternacht sinkt es um 11 Grad, bis zum Morgen noch einmal um 4 Grad. Welche Temperatur zeigt es am Morgen?",
       -9, "(6 − 11) − 4",
       [(-5, "6 − 11", "nur den ersten Abfall gerechnet"),
        (13, "6 + 11 − 4", "den ersten Abfall als Anstieg gerechnet"),
        (-1, "(6 − 11) + 4", "den zweiten Abfall als Anstieg gerechnet")],
       "Bis Mitternacht: 6 − 11 = −5 °C. Bis zum Morgen: −5 − 4 = −9 °C. Probe: 6 − 11 − 4 = −9.",
       einheit="°C")["idee"] = "kette|zwei Temperaturabfälle hintereinander"
'''
# ---------------- potenzen ----------------
NEU[("e_potenzen.py", 167)] = '''B.zahl("vertauschen", "test", 3, "transfer", None,
       "a² heißt a · a. „2 hoch a“ heißt: 2 wird a-mal mit sich selbst malgenommen. Für welche der Zahlen a = 3, 4, 5, 6 ist a² gleich 2 hoch a?",
       4, "4 · 4 und 2 · 2 · 2 · 2",
       [(3, "3 · 3 und 2 · 2 · 2", "9 und 8 für gleich gehalten, weil sie fast gleich sind"),
        (5, "5 · 5 und 2 · 2 · 2 · 2 · 2", "25 und 32 für gleich gehalten, weil sie fast gleich sind"),
        (6, "6 · 6 und 2 · 2 · 2 · 2 · 2 · 2", "36 und 64 für gleich gehalten, weil dieselbe Zahl 6 vorkommt")],
       "Man rechnet beide Werte aus. a = 3: 9 und 8. a = 4: 16 und 16. a = 5: 25 und 32. a = 6: 36 und 64. Nur bei a = 4 sind die Werte gleich.")["idee"] = "sonderfall|ein Wert, bei dem Basis und Exponent gleich wirken"
'''
NEU[("e_potenzen.py", 169)] = '''B.auswahl("vertauschen", "korrektur", 2, "begruenden", None,
          "Ein Kind schreibt 5 · 5 · 5 als 3⁵. Welche Aussage stimmt?",
          ["Das ist falsch, denn die Basis ist 5 und es sind 3 Faktoren, also 5³.",
           "Das ist richtig, denn in 5 · 5 · 5 kommen die Zahlen 3 und 5 vor.",
           "Das ist richtig, denn die Basis ist die Zahl der Faktoren.",
           "Das ist richtig, denn man darf Basis und Exponent tauschen."],
          0,
          {1: "an die Anzahl der Fünfen und die Zahl 3 gedacht, aber die Rollen nicht beachtet",
           2: "Basis und Exponent verwechselt: die Zahl der Faktoren ist der Exponent",
           3: ("gedacht, Basis und Exponent dürfe man tauschen, obwohl 3⁵ = 243 und 5³ = 125", "3 · 3 · 3 · 3 · 3")},
          "In 5 · 5 · 5 wird die Zahl 5 dreimal malgenommen. Die Basis ist 5, der Exponent ist 3: 5³ = 125. 3⁵ wäre 3 · 3 · 3 · 3 · 3 = 243.")["idee"] = "darstellung|Malkette als Potenz schreiben"
'''
NEU[("e_potenzen.py", 170)] = '''B.auswahl("vertauschen", "sicherung", 3, "darstellung", None,
          "Ein Blatt Papier wird gefaltet, jedes Falten verdoppelt die Zahl der Lagen. Welche Potenz gibt die Zahl der Lagen nach 5 Faltungen an?",
          ["2⁵, denn es wird fünfmal mit 2 malgenommen.",
           "5², denn es wird zweimal mit 5 malgenommen.",
           "2 · 5, denn jede Faltung zählt zwei dazu.",
           "2 + 5, denn zu 2 kommt die Zahl der Faltungen."],
          0,
          {1: ("Basis und Exponent vertauscht: 5² = 25 statt 2⁵ = 32", "5 · 5"),
           2: ("Basis mal Exponent gerechnet: 10", "2 · 5"),
           3: ("Basis und Exponent addiert: 7", "2 + 5")},
          "Jede Faltung malnimmt die Lagen mit 2. Nach 5 Faltungen: 2 · 2 · 2 · 2 · 2 = 2⁵ = 32. Die Basis 2 ist der Faktor, der Exponent 5 zählt die Faltungen.")["idee"] = "darstellung|Wachstumsgeschichte als Potenz schreiben"
'''
NEU[("e_potenzen.py", 171)] = '''B.auswahl("vertauschen", "sicherung", 2, "darstellung", None,
          "Welche Zahl ist größer, 7² oder 2⁷?",
          ["2⁷ ist größer, denn 2⁷ = 128 und 7² = 49.",
           "7² ist größer, denn die Basis 7 ist größer als die Basis 2.",
           "Beide sind gleich, denn es kommen dieselben Zahlen 7 und 2 vor.",
           "Man kann das nicht vergleichen, denn die Basen sind verschieden."],
          0,
          {1: "nur die Basen verglichen und die Exponenten nicht beachtet",
           2: "„dieselben Zahlen“ als „gleicher Wert“ gelesen",
           3: "gedacht, nur Potenzen mit gleicher Basis ließen sich vergleichen"},
          "Man rechnet beide Werte aus. 7² = 7 · 7 = 49. 2⁷ = 2 · 2 · 2 · 2 · 2 · 2 · 2 = 128. 128 ist größer als 49.")["idee"] = "vergleich|Basis und Exponent vertauscht, Werte vergleichen"
'''
NEU[("e_potenzen.py", 175)] = '''B.zahl("negativ", "sicherung", 2, "darstellung", None,
       "(−4)² heißt (−4) · (−4). Wie groß ist (−4)²?",
       16, "(0 − 4) · (0 − 4)",
       [(-16, "0 − 4 · 4", "Minus mal Minus als Minus gerechnet"),
        (-8, "(0 − 4) · 2", "Basis mal Exponent gerechnet"),
        (8, "4 · 2", "Basis mal Exponent gerechnet und das Minus weggelassen")],
       "(−4)² = (−4) · (−4). Minus mal Minus ergibt Plus, also 4 · 4 = 16.")["idee"] = "klammer|negative Basis quadrieren"
'''
NEU[("e_potenzen.py", 176)] = '''B.zahl("negativ", "sicherung", 3, "transfer", None,
       "Wie viele ganze Zahlen x erfüllen x² = 25? (x² heißt x · x.)",
       2, "5 und −5",
       [(1, "5", "nur die positive Zahl 5 gefunden"),
        (0, "0", "gedacht, eine negative Zahl könne nicht Basis sein"),
        (25, "5 · 5", "den Wert statt der Zahl der Lösungen genannt")],
       "5 · 5 = 25 und (−5) · (−5) = 25. Andere ganze Zahlen geben 25 nicht: 4 · 4 = 16 und 6 · 6 = 36. Es gibt zwei Zahlen: 5 und −5.")["idee"] = "unmoeglichkeit|zwei Lösungen mit entgegengesetztem Vorzeichen"
'''
START = {"e_formeln.py": 127, "e_ganz.py": 137, "e_potenzen.py": 162}

def bloecke(s):
    zeilen = s.split("\n"); out = []; i = 0
    while i < len(zeilen):
        if zeilen[i].startswith("B.") and not zeilen[i].startswith("B = "):
            j = i
            while '["idee"] =' not in zeilen[j]: j += 1
            out.append((i, j)); i = j + 1
        else: i += 1
    return zeilen, out

for fn, start in START.items():
    s = open(fn, encoding="utf-8").read()
    zeilen, bl = bloecke(s)
    for (a, b), n in reversed(list(zip(bl, range(start, start + len(bl))))):
        if (fn, n) in NEU:
            zeilen[a:b + 1] = NEU[(fn, n)].rstrip("\n").split("\n")
    open(fn, "w", encoding="utf-8").write("\n".join(zeilen))
print("ok")
