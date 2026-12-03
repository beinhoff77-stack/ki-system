from kern_erg import Bau

B = Bau("groessen.proportional", "M5 4 Größen und ihre Einheiten (Schlussrechnung und Dreisatz in Sachaufgaben)", {
    "dreisatz": "Die Übungen rechnen mit dem Dreisatz: von der bekannten Menge auf 1 Stück und dann auf die gesuchte Menge, auf beiden Seiten dasselbe.",
    "sach": "Die Übungen prüfen zuerst, ob eine Sachaufgabe proportional ist, und rechnen dann mit dem Dreisatz.",
    "aenderung": "Die Übungen berechnen und deuten Änderungsraten: Änderung geteilt durch Zeitspanne.",
    "verhaeltnis": "Die Übungen stellen Verhältnisgleichungen auf und lösen sie: erst den Faktor, dann mal oder geteilt je nach Platz von x.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, idee, kopf, zeilen):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


def graf(e, idee, g):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = g
    return e


# ---------------- dreisatz (VT5-081 bis 085) ----------------
tab(B.auswahl("dreisatz", "test", 3, "begruenden", "zwei_wege",
              "Jedes Brötchen kostet gleich viel: 6 Brötchen kosten 300 Cent. Ina und Tom rechnen auf verschiedenen Wegen den Preis von 15 Brötchen aus und kommen beide auf 750 Cent. Warum ist das kein Zufall?",
              ["Beide tun bei Brötchen und Preis jedes Mal dasselbe, denn bei proportionalen Größen bleibt das dann immer richtig.",
               "Beide gehen über 1 Brötchen, denn jeder Dreisatz muss über genau 1 Stück gehen.",
               "Das Ergebnis hängt nur vom Preis ab, denn die 300 Cent bleiben auf beiden Wegen gleich.",
               "Nur Toms Weg ist richtig, denn er kommt mit kleineren Zahlen aus und rechnet dadurch genauer."],
              0,
              {1: "Toms Weg falsch gelesen: Er geht über 3 Brötchen, nicht über 1 Brötchen",
               2: "geglaubt, nur der Preis zähle; die Zahl der Brötchen wird aber auch geteilt und mit demselben Faktor malgenommen",
               3: "kleinere Zahlen für richtiger gehalten; Ina hat aber auch richtig gerechnet"},
              "Ina teilt beide Seiten durch 6 und nimmt dann beide Seiten mal 15. Tom teilt beide Seiten durch 2 und nimmt dann beide Seiten mal 5. Bei beiden wird links und rechts dasselbe getan. Bei proportionalen Größen bleibt das Verhältnis von Brötchen zu Preis dann gleich, egal über welche Zwischenmenge man geht."),
    "zwei_wege|zwei Wege zum selben Ergebnis erklären",
    ["Schritt", "Ina", "Tom"],
    [["1", "300 : 6 = 50 Cent für 1 Brötchen", "300 : 2 = 150 Cent für 3 Brötchen"], ["2", "50 · 15 = 750 Cent", "150 · 5 = 750 Cent"]])
B.luecken("dreisatz", "korrektur", 2, "fehler", "fehler_detektiv",
          "6 Eintrittskarten kosten 24 €. Ein Kind rechnet den Preis für 9 Karten über 3 Karten.\n" +
          "Zeile 1: 3 Karten sind die Hälfte, also 24 € : 2 = 12 €.\nZeile 2: 9 Karten sind dreimal 3 Karten.\nZeile 3: Also kosten 9 Karten 12 € · 2 = 24 €.\nZeile 4: 9 Karten kosten 24 €.\n" + ZF + "wie viel Euro kosten 9 Karten richtig?",
          "Fehler in Zeile □, 9 Karten kosten □ €", [3, 36], ["3", "12 · 3"],
          [(1, 2, "2", "Zeile 2 gewählt, aber 9 Karten sind wirklich dreimal 3 Karten"),
           (2, 24, "12 · 2", "mit dem Faktor 2 der Halbierung noch einmal gerechnet"),
           (2, 15, "12 + 3", "3 Karten mehr, also 3 € dazu")],
          "Zeile 3 ist falsch: 9 Karten sind dreimal 3 Karten, also wird auch der Preis mit 3 malgenommen: 12 € · 3 = 36 €. Mit 2 hat das Kind den Faktor der Halbierung noch einmal benutzt.")["idee"] = "fehler|Fehler-Detektiv: beim Zurückrechnen mit dem falschen Faktor malgenommen"
B.zahl("dreisatz", "korrektur", 2, "rueckwaerts", "umkehren",
       "3 kg Birnen kosten 12 €. Wie viele kg bekommt man für 20 €?",
       5, "20 : 12 · 3",
       [(11, "3 + 20 − 12", "8 € mehr, also 8 kg mehr dazu"),
        (60, "3 · 20", "die Menge mit dem Preis malgenommen"),
        (4, "12 : 3", "nur den Preis für 1 kg genannt")],
       "Denkhilfe: Rückwärts heißt: Aus dem Preis auf die Menge schließen, also durch den Preis für 1 kg teilen. Für 1 kg zahlt man 12 € : 3 = 4 €. Für 20 € bekommt man 20 € : 4 € = 5 kg. Probe: 5 kg kosten 5 · 4 € = 20 €.")["idee"] = "umkehr|von der Zahl der Euro auf die Zahl der kg schließen"
tab(B.luecken("dreisatz", "sicherung", 2, "darstellung", None,
              "Die Tabelle zeigt einen Dreisatz. 5 Brötchen kosten 200 Cent. Wie viel Cent kostet 1 Brötchen, und wie viel kosten 7 Brötchen?",
              "1 Brötchen: □ Cent, 7 Brötchen: □ Cent", [40, 280], ["200 : 5", "200 : 5 · 7"],
              [(1, 1000, "200 · 5", "mit der Menge malgenommen statt geteilt"),
               (2, 1400, "200 · 7", "den Preis von 5 Brötchen mit 7 malgenommen"),
               (2, 47, "40 + 7", "7 dazugezählt statt mit 7 malgenommen")],
              "Zeile 2: Beide Seiten durch 5. 1 Brötchen kostet 200 Cent : 5 = 40 Cent. Zeile 3: Beide Seiten mal 7. 7 Brötchen kosten 40 Cent · 7 = 280 Cent."), "darstellung|Dreisatz-Tabelle mit zwei fehlenden Zeilen",
    ["Zeile", "Brötchen", "Preis in Cent"], [["1: bekannt", "5", "200"], ["2: durch 5", "1", "?"], ["3: mal 7", "7", "?"]])
B.luecken("dreisatz", "sicherung", 3, "transfer", "anwenden",
          "Ein Drucker druckt gleichmäßig. In 6 Minuten druckt er 90 Seiten. Wie viele Seiten druckt er in 1 Minute? Und wie viele in 10 Minuten?",
          "In 1 Minute: □ Seiten, in 10 Minuten: □ Seiten", [15, 150], ["90 : 6", "90 : 6 · 10"],
          [(1, 540, "90 · 6", "die Seiten mit den Minuten malgenommen"),
           (2, 100, "90 + 10", "10 Minuten zu den 90 Seiten addiert"),
           (2, 900, "90 · 10", "die Seiten von 6 Minuten mit 10 malgenommen")],
          "In 1 Minute druckt er 90 : 6 = 15 Seiten. In 10 Minuten druckt er 15 · 10 = 150 Seiten. Probe: In 6 Minuten sind es 6 · 15 = 90 Seiten.")["idee"] = "transfer|Drucker mit gleichbleibendem Tempo: auf 1 Minute und dann auf 10 Minuten"

# ---------------- sach (VT5-086 bis 090) ----------------
B.auswahl("sach", "sicherung", 3, "begruenden", "verfahren_waehlen",
          "Eine dieser Aufgaben passt zum Dreisatz. Welche, und welches Ergebnis kommt heraus?",
          ["Zug: In 3 Stunden fährt er gleichmäßig 240 km. Für 5 Stunden: 240 : 3 · 5 = 400 km.",
           "Ei: Ein Ei kocht 6 Minuten. 4 Eier im Topf brauchen 6 · 4 = 24 Minuten.",
           "Taxi: 5 € Grundpreis, 2 km kosten 9 €. 6 km kosten 9 : 2 · 6 = 27 €.",
           "Ben: Mit 10 Jahren ist er 140 cm groß. Mit 20 Jahren: 140 · 2 = 280 cm."],
          0,
          {1: "geglaubt, mehr Eier brauchen mehr Zeit; die Kochzeit hängt aber nicht von der Zahl der Eier ab",
           2: "nicht beachtet, dass schon der Grundpreis bezahlt wird: zu 0 km gehört nicht 0 €",
           3: "doppelt so alt mit doppelt so groß verwechselt"},
          "Der Dreisatz passt nur, wenn doppelt so viel doppelten Wert gibt und zu 0 auch 0 gehört. Beim Zug stimmt das: In 1 Stunde fährt er 240 : 3 = 80 km, in 5 Stunden 80 · 5 = 400 km. Die Kochzeit eines Eis ändert sich nicht mit der Zahl der Eier. Beim Taxi zählt der Grundpreis schon bei 0 km. Ben wird nicht doppelt so groß, wenn er doppelt so alt wird.")["idee"] = "verfahren|prüfen, ob der Dreisatz passt, und dann rechnen"
B.luecken("sach", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Maler streicht 3 Stühle in 6 Stunden. Er arbeitet immer gleich schnell. Ein Kind rechnet, wie lange er für 9 Stühle braucht.\n" +
          "Zeile 1: Mehr Stühle, entsprechend mehr Zeit: proportional.\nZeile 2: Für 1 Stuhl braucht er 6 : 3 = 2 Stunden.\nZeile 3: 9 Stühle brauchen 2 Stunden · 3 = 6 Stunden.\nZeile 4: Der Maler braucht für 9 Stühle 6 Stunden.\n" + ZF + "wie viele Stunden braucht er richtig?",
          "Fehler in Zeile □, 9 Stühle brauchen □ Stunden", [3, 18], ["3", "2 · 9"],
          [(1, 2, "2", "Zeile 2 gewählt, aber 6 : 3 = 2 stimmt"),
           (2, 6, "2 · 3", "mit den 3 Stühlen aus der Aufgabe malgenommen statt mit 9"),
           (2, 11, "2 + 9", "2 Stunden und 9 Stühle addiert")],
          "Zeile 3 ist falsch: Für 9 Stühle muss man mit 9 malnehmen, nicht mit 3. 2 Stunden · 9 = 18 Stunden. Mit 3 hat das Kind wieder den Preis für 3 Stühle berechnet.")["idee"] = "fehler|Fehler-Detektiv: mit der alten statt der neuen Menge malgenommen"
B.zahl("sach", "korrektur", 2, "parameter", None,
       "Das Rezept für 4 Personen braucht 600 g Mehl. Mia lädt 2 Gäste mehr ein, es essen also 6 Personen. Wie viel Gramm Mehl braucht sie mehr als im Rezept?",
       300, "600 : 4 · 2",
       [(900, "600 : 4 · 6", "das Mehl für alle 6 Personen genannt, nicht den Mehrbedarf"),
        (1200, "600 · 2", "das Rezept verdoppelt statt 2 Personen mehr"),
        (150, "600 : 4", "nur das Mehl für 1 Person genommen")],
       "Für 1 Person braucht man 600 g : 4 = 150 g. Für 2 Personen mehr braucht man 150 g · 2 = 300 g. Probe: 6 Personen brauchen 900 g, das sind 300 g mehr als 600 g.")["idee"] = "parameter|nur den Unterschied zum Rezept ausrechnen"
B.auswahl("sach", "sicherung", 2, "transfer", None,
          "Für 4 Hefte bezahlt man 18 €. Welche Rechnung gibt den Preis für 12 Hefte?",
          ["18 € · 3, denn 12 Hefte sind dreimal so viele wie 4 Hefte.",
           "18 € · 8, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.",
           "18 € + 8 €, denn 12 Hefte sind 8 Hefte mehr als 4 Hefte.",
           "18 € : 4, denn man muss den Preis durch die Zahl der Hefte teilen."],
          0,
          {1: "die 8 zusätzlichen Hefte als Faktor zum Malnehmen benutzt",
           2: "plus gerechnet: 8 Hefte mehr, also 8 € mehr",
           3: "nur auf 1 Heft geschlossen und dann nicht weitergerechnet"},
          "12 Hefte sind dreimal so viele wie 4 Hefte: 12 : 4 = 3. Auf beiden Seiten dasselbe: Auch der Preis wird mit 3 malgenommen. 18 € · 3 = 54 €.")["idee"] = "rechenweg|die passende Rechnung für 12 Hefte wählen"
B.luecken("sach", "test", 3, "transfer", "anwenden",
          "Ein Auto verbraucht 6 Liter Benzin auf 100 km. Es fährt immer gleich. Wie viele Liter braucht es auf 250 km? Und wie weit kommt es mit 9 Litern?",
          "Auf 250 km: □ Liter, mit 9 Litern: □ km", [15, 150], ["6 : 100 · 250", "9 : 6 · 100"],
          [(1, 1500, "6 · 250", "die Liter mit den km malgenommen"),
           (1, 256, "6 + 250", "Liter und km addiert"),
           (2, 109, "100 + 9", "9 Liter zu den 100 km addiert"),
           (2, 900, "9 · 100", "die 9 Liter mit 100 malgenommen, ohne durch 6 zu teilen")],
          "Auf 50 km braucht das Auto die Hälfte von 6 Litern: 3 Liter. 250 km sind fünfmal 50 km: 3 Liter · 5 = 15 Liter. Mit 9 Litern kommt es 9 : 6 = 1,5-mal so weit wie mit 6 Litern: 100 km · 1,5 = 150 km.")["idee"] = "transfer|Autoverbrauch gleichmäßig: in beide Richtungen schließen"

# ---------------- aenderung (VT5-091 bis 095) ----------------
tab(B.luecken("aenderung", "test", 3, "transfer", None,
              "Ein Becken wird gefüllt. Die Tabelle zeigt, wie viel Wasser zu welcher Uhrzeit im Becken ist. Wie groß ist die Änderungsrate von 6 bis 8 Uhr und von 14 bis 16 Uhr? Von 8 bis 14 Uhr kommt das Wasser gleichmäßig dazu. Um wie viel Uhr sind 210 Liter im Becken?",
              "6 bis 8 Uhr: □ Liter pro Stunde, 14 bis 16 Uhr: □ Liter pro Stunde, 210 Liter um □ Uhr", [25, 15, 11],
              ["(150 − 100) : (8 − 6)", "(300 − 270) : (16 − 14)", "8 + (210 − 150) : ((270 − 150) : (14 − 8))"],
              [(1, 50, "150 − 100", "die Änderung nicht durch die Zeitspanne geteilt"),
               (2, 30, "300 − 270", "die Änderung nicht durch die Zeitspanne geteilt"),
               (3, 3, "(210 − 150) : 20", "nur die Dauer von 3 Stunden genannt, nicht die Uhrzeit"),
               (3, 12, "8 + (210 − 150) : 15", "mit der Rate 15 von 14 bis 16 Uhr gerechnet"),
               (3, 8, "8", "die Uhrzeit des Startwerts genannt")],
              "6 bis 8 Uhr: 50 Liter : 2 Stunden = 25 Liter pro Stunde. 14 bis 16 Uhr: 30 Liter : 2 Stunden = 15 Liter pro Stunde. Denkhilfe: Von 8 bis 14 Uhr steigt das Wasser um 120 Liter in 6 Stunden, das sind 20 Liter pro Stunde. Um 8 Uhr sind es 150 Liter, bis 210 Liter fehlen 60 Liter. 60 : 20 = 3 Stunden nach 8 Uhr, also um 11 Uhr."), "vergleich|zwei Raten aus der Tabelle und die Uhrzeit für einen Wasserstand bei gleichmäßigem Zulauf",
    ["Uhrzeit", "6 Uhr", "8 Uhr", "14 Uhr", "16 Uhr"], [["Wasser in Litern", "100", "150", "270", "300"]])
B.luecken("aenderung", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Wassertank hat um 8 Uhr 50 Liter und um 11 Uhr 80 Liter. Ein Kind berechnet die Änderungsrate.\n" +
          "Zeile 1: Die Änderung ist 80 − 50 = 30 Liter.\nZeile 2: Die Zeitspanne ist 11 − 8 = 3 Stunden.\nZeile 3: Die Änderungsrate ist 30 − 3 = 27 Liter pro Stunde.\nZeile 4: Es kommen 27 Liter pro Stunde dazu.\n" + ZF + "wie groß ist die Änderungsrate richtig?",
          "Fehler in Zeile □, Rate □ Liter pro Stunde", [3, 10], ["3", "30 : 3"],
          [(1, 2, "2", "Zeile 2 gewählt, aber 11 − 8 = 3 stimmt"),
           (2, 27, "30 − 3", "minus statt geteilt gerechnet"),
           (2, 30, "30", "nur die Änderung genannt, nicht durch die Zeitspanne geteilt")],
          "Zeile 3 ist falsch: Die Änderungsrate ist die Änderung geteilt durch die Zeitspanne: 30 : 3 = 10 Liter pro Stunde. Minus rechnet man hier nicht.")["idee"] = "fehler|Fehler-Detektiv: Änderung minus Zeitspanne statt geteilt"
B.zahl("aenderung", "korrektur", 2, "rueckwaerts", "umkehren",
       "Das Wasser in einem Becken sinkt gleichmäßig um 6 cm pro Stunde. Um 14 Uhr steht es 60 cm hoch. Wie hoch stand es um 9 Uhr, 5 Stunden früher?",
       90, "60 + 6 · 5",
       [(30, "60 − 6 · 5", "beim Zurückrechnen wieder abgezogen statt dazugezählt"),
        (66, "60 + 6", "nur eine Stunde zurückgerechnet"),
        (5, "14 − 9", "nur die Zeitspanne genannt")],
       "Denkhilfe: Das Wasser sinkt. Rückwärts in der Zeit ist es also höher gewesen: Man zählt dazu, nicht ab. Von 9 bis 14 Uhr vergehen 5 Stunden. In dieser Zeit sinkt das Wasser um 6 cm · 5 = 30 cm. Um 9 Uhr stand es also 30 cm höher als um 14 Uhr: 60 cm + 30 cm = 90 cm.")["idee"] = "umkehr|vom Endstand mit negativer Rate zum Anfangsstand zurückrechnen"
B.auswahl("aenderung", "sicherung", 2, "begruenden", None,
          "Lara sagt: „Von 10 Uhr bis 12 Uhr sank die Temperatur von 18 °C auf 14 °C. Die Änderungsrate ist 4 : 2 = 2 °C pro Stunde, es wird also jede Stunde wärmer.“ Was stimmt?",
          ["Falsch, denn es wird kälter: Die Änderungsrate ist −2 °C pro Stunde.",
           "Richtig, denn 4 : 2 = 2 ist die Änderung geteilt durch die Zeitspanne.",
           "Falsch, denn man muss die Endwerte teilen: 14 : 18 gibt die Änderungsrate.",
           "Falsch, denn die Zeitspanne ist 12 Stunden und die Rate ist deshalb 4 : 12."],
          0,
          {1: "nur die Rechnung gesehen und nicht beachtet, dass die Temperatur sinkt",
           2: "die Endwerte geteilt statt der Änderung durch die Zeitspanne",
           3: "die Uhrzeit 12 als Zeitspanne genommen"},
          "Die Temperatur sinkt um 4 °C in 2 Stunden. Die Änderung ist negativ, also ist auch die Änderungsrate negativ: −4 : 2 = −2 °C pro Stunde. Es wird jede Stunde 2 °C kälter, nicht wärmer.")["idee"] = "gegenmeinung|Vorzeichen der Änderungsrate bei Abnahme"
graf(B.luecken("aenderung", "sicherung", 3, "darstellung", None,
               "Der Graph zeigt die Temperatur an einem Tag: nach rechts die Uhrzeit, nach oben die Temperatur in °C. Der Graph ist eine gerade Linie. Wie groß ist die Änderungsrate? Und wie warm ist es um 11 Uhr?",
               "Rate: □ °C pro Stunde, um 11 Uhr: □ °C", [3, 15], ["(24 − 6) : (14 − 8)", "6 + 3 · 3"],
               [(1, 18, "24 − 6", "nur die Änderung genommen, nicht durch die Zeitspanne geteilt"),
                (1, 4, "24 : 6", "die beiden Temperaturen geteilt"),
                (2, 9, "6 + 3", "nur eine Stunde gerechnet"),
                (2, 21, "24 − 3", "vom Endwert nur eine Stunde abgezogen")],
               "Von 8 bis 14 Uhr steigt die Temperatur von 6 °C auf 24 °C. Das sind 18 °C in 6 Stunden. Rate: 18 : 6 = 3 °C pro Stunde. Von 8 bis 11 Uhr sind es 3 Stunden: 6 °C + 3 · 3 °C = 15 °C."), "darstellung|zwei Punkte im Graphen ablesen und die Rate nutzen",
     {"typ": "koordinaten", "x": [6, 16], "y": [0, 28], "schritt_x": 2, "schritt_y": 4, "name_x": "Uhrzeit", "name_y": "°C",
      "punkte": [{"x": 8, "y": 6}, {"x": 14, "y": 24}], "graphen": [{"art": "linear", "m": 3, "t": -18, "bereich": [8, 14]}]})

# ---------------- verhaeltnis (VT5-096 bis 100) ----------------
B.auswahl("verhaeltnis", "test", 3, "begruenden", "verfahren_waehlen",
          "4 Becher Saft brauchen 12 Orangen. Anna fragt nach den Orangen für 7 Becher: 12 : 4 = x : 7. Ben fragt nach den Bechern für 21 Orangen: 12 : 4 = 21 : x. Was stimmt?",
          ["Bei Anna ist x = 21 Orangen, bei Ben ist x = 7 Becher, denn bei Anna wird mit 3 malgenommen, bei Ben durch 3 geteilt.",
           "Beide haben x = 21, denn x wird immer mit dem Faktor 3 malgenommen: 7 · 3 = 21.",
           "Beide haben x = 7, denn x wird immer durch den Faktor 3 geteilt: 21 : 3 = 7.",
           "Bei Anna ist x = 7 Orangen, bei Ben ist x = 21 Becher, denn wo x vorn steht, wird geteilt, und wo x hinten steht, wird malgenommen."],
          0,
          {1: "immer mit dem Faktor malgenommen, auch wenn x hinten steht",
           2: "immer durch den Faktor geteilt, auch wenn x vorn steht",
           3: "mal und geteilt vertauscht: x vorn heißt malnehmen, x hinten heißt teilen"},
          "Der Faktor ist 12 : 4 = 3. Bei Anna steht x vorn: x : 7 = 3, also x = 3 · 7 = 21 Orangen. Bei Ben steht x hinten: 21 : x = 3, also x = 21 : 3 = 7 Becher. Probe: 21 : 7 = 3.")["idee"] = "gleichung_lesen|dieselbe Gleichung, x an zwei verschiedenen Plätzen, im Zusammenhang mit einer Geschichte"
B.luecken("verhaeltnis", "korrektur", 2, "fehler", "fehler_detektiv",
          "Für 2 Brote braucht man 8 Eier. Wie viele Brote kann man mit 20 Eiern backen? Die Gleichung ist 8 : 2 = 20 : x. Dabei steht x für die gesuchte Zahl.\n" +
          "Zeile 1: Der Faktor ist 8 : 2 = 4.\nZeile 2: Also gilt 20 : x = 4.\nZeile 3: x steht hinten, also rechnet man mal: x = 20 · 4 = 80.\nZeile 4: Man kann 80 Brote backen.\n" + ZF + "wie viele Brote sind es richtig?",
          "Fehler in Zeile □, man kann □ Brote backen", [3, 5], ["3", "20 : 4"],
          [(1, 2, "2", "Zeile 2 gewählt, aber 20 : x = 4 stimmt"),
           (2, 80, "20 · 4", "mit dem Faktor malgenommen, obwohl x hinten steht"),
           (2, 24, "20 + 4", "den Faktor dazugezählt")],
          "Zeile 3 ist falsch: 20 : x = 4 heißt, dass 20 geteilt durch x den Faktor 4 gibt. x steht hinten, also teilt man: x = 20 : 4 = 5. Probe: 20 : 5 = 4.")["idee"] = "fehler|Fehler-Detektiv: x steht hinten, aber es wird malgenommen"
B.auswahl("verhaeltnis", "korrektur", 2, "begruenden", "verfahren_waehlen",
          "5 Hefte kosten 15 €. Wie viel kosten 8 Hefte? Anna schreibt 15 : 5 = x : 8. Ben schreibt 15 : 5 = 8 : x. Dabei steht x für den gesuchten Preis. Wer hat recht?",
          ["Nur Anna, denn auf beiden Seiten steht Preis : Anzahl.",
           "Nur Ben, denn die 8 muss neben der 5 stehen.",
           "Beide, denn man darf die Zahlen in der Gleichung beliebig tauschen.",
           "Keiner, denn bei einer Verhältnisgleichung muss x immer ganz links stehen."],
          0,
          {1: "gemeint, dass gleiche Mengen nebeneinander stehen müssen; x ist aber der Preis und gehört zu den 8 Heften",
           2: "geglaubt, die Zahlen dürften beliebig getauscht werden; dann steht links Preis : Anzahl und rechts Anzahl : Preis",
           3: "geglaubt, x müsse immer links stehen; man darf die Seiten aber tauschen"},
          "Links steht 15 € : 5 Hefte, also Preis : Anzahl. Rechts muss dann auch Preis : Anzahl stehen: x : 8. Anna hat recht. Ben hat rechts Anzahl : Preis geschrieben, das passt nicht. Anna rechnet: 15 : 5 = 3, x = 3 · 8 = 24 €.")["idee"] = "aufstellen|welche Verhältnisgleichung gehört zur Aufgabe"
B.zahl("verhaeltnis", "sicherung", 2, "transfer", None,
       "Lena kauft 7 Stifte für 28 €. Die Gleichung für 12 Stifte ist 28 : 7 = x : 12. Dabei steht x für den Preis der 12 Stifte in Euro. Wie viel Euro kosten 12 Stifte?",
       48, "28 : 7 · 12",
       [(40, "28 + 12", "12 dazugezählt statt mit dem Faktor malgenommen"),
        (84, "7 · 12", "die Zahl der Stifte mit 12 malgenommen"),
        (4, "28 : 7", "nur den Faktor genannt, nicht mit 12 malgenommen")],
       "Der Faktor ist 28 : 7 = 4 € je Stift. x steht vorn, also rechnet man mal: x = 4 · 12 = 48 €. Probe: 48 : 12 = 4.")["idee"] = "anwenden|Verhältnisgleichung mit x vorn lösen"
B.luecken("verhaeltnis", "sicherung", 3, "rueckwaerts", "umkehren",
          "Für 6 Becher Kakao braucht man 450 g Zucker. Die Gleichung ist 450 : 6 = 1 125 : x. Dabei steht x für die Zahl der Becher, die man mit 1 125 g Zucker machen kann. Wie viel Gramm Zucker braucht man für 1 Becher? Und wie viele Becher kann man mit 1 125 g machen?",
          "Zucker für 1 Becher: □ g, Becher mit 1 125 g: □", [75, 15], ["450 : 6", "1 125 : 75"],
          [(1, 2700, "450 · 6", "mit der Zahl der Becher malgenommen"),
           (1, 456, "450 + 6", "6 Becher zu den 450 g addiert"),
           (2, 84375, "1 125 · 75", "mit dem Faktor malgenommen, obwohl x hinten steht"),
           (2, 1050, "1 125 − 75", "den Faktor abgezogen")],
          "Denkhilfe: Der Faktor ist bekannt. Steht x hinten, teilt man durch den Faktor. Der Faktor ist 450 : 6 = 75 g je Becher. Dann gilt 1 125 : x = 75. x steht hinten, also teilt man: x = 1 125 : 75 = 15 Becher. Probe: 15 · 75 = 1 125.")["idee"] = "rueckwaerts|x steht hinten: durch den Faktor teilen"
