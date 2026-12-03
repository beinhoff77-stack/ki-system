from kern import Bau

B = Bau("messen.kreisberechnung", "M8 7 Kreis und Zylinder", {
    "umfang": "Die Übungen berechnen den Umfang aus Radius oder Durchmesser.",
    "flaeche": "Die Übungen berechnen den Flächeninhalt aus Radius oder Durchmesser.",
    "exakt": "Die Übungen geben Umfang und Fläche exakt mit π an und rechnen vom Umfang auf den Radius.",
    "verstehen": "Die Übungen suchen Fehler in Kreisformeln und vergleichen Faktoren bei Änderung des Radius.",
    "sektor": "Die Übungen berechnen Bogen und Fläche eines Kreisausschnitts aus r und α.",
    "zusammengesetzt": "Die Übungen berechnen Kreisringe und Flächen aus Kreisteilen.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def figur(e, g):
    e["aufgabe"]["f"]["grafik"] = g


# ---------------- umfang ----------------
B.luecken("umfang", "test", 3, "transfer", None,
          "Ein Rad hat den Durchmesser 50 cm. Rechne mit π ≈ 3,14. Wie viele cm ist der Umfang, und nach wie vielen Umdrehungen hat das Rad 31,4 m zurückgelegt?",
          "Umfang: □ cm, Umdrehungen: □", [157, 20], ["3,14 · 50", "31,4 · 100 : 157"],
          [(1, 7850, "3,14 · 50 · 50", "den Durchmesser quadriert (Flächenformel)"), (1, 314, "3,14 · 100", "den Durchmesser noch einmal verdoppelt"),
           (2, 2, "314 : 157", "31,4 m falsch als 314 cm umgerechnet"), (2, 40, "3140 : 78,5", "mit dem falschen Umfang 78,5 cm gerechnet")],
          "Umfang: u = π · d = 3,14 · 50 cm = 157 cm. Der Weg: 31,4 m = 3 140 cm. Eine Umdrehung legt 157 cm zurück, also braucht das Rad 3 140 : 157 = 20 Umdrehungen.")["idee"] = "transfer|Umfang und Umdrehungen mit Einheitenwechsel"
B.luecken("umfang", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet den Umfang eines Kreises mit r = 7 cm (π ≈ 3,14).\nZeile 1: Der Radius ist r = 7 cm.\nZeile 2: Der Durchmesser ist d = 7 : 2 = 3,5 cm.\nZeile 3: Der Umfang ist u = 3,14 · 3,5 = 10,99 cm.\nZeile 4: Das Etikett muss also etwa 11 cm lang sein.\n" + ZF + "wie groß ist d richtig?",
          "Fehler in Zeile □, richtig: d = □ cm", [2, 14], ["2", "7 · 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt schon in Zeile 2"), (2, 7, "7", "den Radius als Durchmesser übernommen"), (2, 49, "7 · 7", "den Radius quadriert")],
          "Der Durchmesser ist doppelt so lang wie der Radius: d = 2 · 7 = 14 cm, nicht die Hälfte. Dann u = 3,14 · 14 = 43,96 cm, etwa 44 cm.")["idee"] = "fehler|Fehler-Detektiv: Durchmesser halbiert statt verdoppelt"
B.auswahl("umfang", "korrektur", 2, "begruenden", None,
          "Ein Kreis hat den Durchmesser 10 cm. Welche Aussage über den Umfang u stimmt?",
          ["u liegt zwischen 30 cm und 40 cm, denn u ist etwas mehr als dreimal so lang wie d.", "u liegt zwischen 20 cm und 30 cm, denn u ist ungefähr doppelt so lang wie d.",
           "u liegt zwischen 10 cm und 20 cm, denn u ist ungefähr so lang wie d.", "u liegt zwischen 40 cm und 50 cm, denn u ist ungefähr viermal so lang wie d."], 0,
          {1: "u = π · d mit 2 statt π verwechselt", 2: "den Umfang mit dem Durchmesser gleichgesetzt", 3: "das Quadrat (4 · d) als Umfang genommen; es liegt außerhalb des Kreises"},
          "Das Sechseck innen hat 3 · d, das Quadrat außen 4 · d. Der Kreis liegt dazwischen: u ≈ 3,14 · 10 = 31,4 cm, also zwischen 30 cm und 40 cm.")["idee"] = "zusammenhang|Umfang als etwas mehr als das Dreifache von d"
B.zahl("umfang", "sicherung", 2, "parameter", None,
       "Der Stamm einer Eiche hat den Durchmesser 40 cm und wächst auf 50 cm. Um wie viel cm wird der Umfang größer? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.",
       31.4, "3,14 · 50 − 3,14 · 40",
       [(62.8, "2 · 3,14 · 10", "den Zuwachs des Durchmessers verdoppelt"), (10, "50 − 40", "nur den Zuwachs des Durchmessers angegeben"), (15.7, "3,14 · 10 : 2", "nur den halben Zuwachs mit π malgenommen")],
       "Der Umfang ist u = π · d. Vorher 3,14 · 40 = 125,6 cm, nachher 3,14 · 50 = 157 cm. Der Unterschied ist 31,4 cm, also π mal der Zuwachs 10 cm.", einheit="cm", runden=1)["idee"] = "was_waere_wenn|Durchmesser wächst um 10 cm"
B.zahl("umfang", "sicherung", 3, "transfer", "anwenden",
       "Zwei Läufer laufen je einen ganzen Kreis, der eine mit dem Radius 30 m, der andere mit dem Radius 33 m. Um wie viel m ist der äußere Weg länger? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.",
       18.8, "2 · 3,14 · 33 − 2 · 3,14 · 30",
       [(9.4, "3,14 · 3", "den Radiusunterschied nicht verdoppelt", 1), (3, "33 − 30", "nur die Radien verglichen"), (6, "2 · 3", "den Radiusunterschied verdoppelt, aber ohne π gerechnet")],
       "Innen: 2 · 3,14 · 30 = 188,4 m. Außen: 2 · 3,14 · 33 = 207,24 m. Unterschied: 207,24 − 188,4 = 18,84 m, gerundet 18,8 m. Kürzer: 2 · π · 3 m.", einheit="m", runden=1)["idee"] = "groessenvergleich|zwei Kreisbahnen"

# ---------------- flaeche ----------------
B.luecken("flaeche", "test", 3, "transfer", None,
          "Ein Kreis mit dem Durchmesser 20 cm liegt in einem quadratischen Karton mit der Seitenlänge 20 cm. Rechne mit π ≈ 3,14. Wie groß ist die Kreisfläche, und wie viel cm² Karton bleiben frei?",
          "Kreis: □ cm², frei: □ cm²", [314, 86], ["3,14 · 10 · 10", "20 · 20 − 3,14 · 10 · 10"],
          [(1, 1256, "3,14 · 20 · 20", "den Durchmesser statt den Radius quadriert"), (1, 400, "20 · 20", "die Quadratfläche statt der Kreisfläche angegeben"),
           (2, -856, "400 − 1256", "mit der zu großen Kreisfläche 1 256 cm² weitergerechnet"), (2, 0, "400 − 400", "gemeint, der Kreis fülle den Karton ganz aus")],
          "Der Radius ist 20 : 2 = 10 cm. Kreisfläche: 3,14 · 10 · 10 = 314 cm². Das Quadrat hat 20 · 20 = 400 cm². Frei bleiben 400 − 314 = 86 cm².")["idee"] = "transfer|Kreis im Quadrat: Rest berechnen"
B.luecken("flaeche", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet die Fläche eines Kreises mit d = 14 cm (π ≈ 3,14).\nZeile 1: Der Radius ist r = 14 : 2 = 7 cm.\nZeile 2: Zuerst quadrieren: r² = 7 · 2 = 14 cm².\nZeile 3: Dann mal π: A = 3,14 · 14 = 43,96 cm².\nZeile 4: Der Kreis bedeckt also etwa 44 cm².\n" + ZF + "wie groß ist r² richtig?",
          "Fehler in Zeile □, richtig: r² = □ cm²", [2, 49], ["2", "7 · 7"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt schon in Zeile 2"), (2, 14, "7 · 2", "mal 2 gerechnet statt mal sich selbst"), (2, 196, "14 · 14", "den Durchmesser quadriert")],
          "r² heißt r mal r: 7 · 7 = 49 cm². Dann A = 3,14 · 49 = 153,86 cm², etwa 153,9 cm².")["idee"] = "fehler|Fehler-Detektiv: quadrieren ist nicht verdoppeln"
B.auswahl("flaeche", "korrektur", 2, "darstellung", None,
          "Ein Kreis hat den Durchmesser 12 cm. Welcher Term gibt seinen Flächeninhalt in cm² an (π ≈ 3,14)?",
          ["3,14 · 6 · 6", "3,14 · 12 · 12", "3,14 · 12 : 2", "3,14 · 6 · 2"], 0,
          {1: "den Durchmesser statt den Radius quadriert", 2: "durch 2 geteilt statt quadriert", 3: "den Radius verdoppelt statt quadriert"},
          "Erst den Radius: 12 : 2 = 6 cm. Dann A = π · r · r = 3,14 · 6 · 6 = 113,04 cm².")["idee"] = "zusammenhang|Term mit dem Radius aufstellen"
B.zahl("flaeche", "sicherung", 2, "transfer", None,
       "Ein runder Teich hat den Durchmesser 8 m. Eine Folie kostet 5 € je m². Wie viel € kostet die Folie für den ganzen Teich? Rechne mit π ≈ 3,14 und runde auf eine Nachkommastelle.",
       251.2, "3,14 · 4 · 4 · 5",
       [(1004.8, "3,14 · 8 · 8 · 5", "den Durchmesser statt den Radius quadriert"), (125.6, "2 · 3,14 · 4 · 5", "den Umfang statt der Fläche genommen"), (50.2, "3,14 · 4 · 4", "den Preis vergessen", 1)],
       "Der Radius ist 4 m. Fläche: 3,14 · 4 · 4 = 50,24 m². Preis: 50,24 · 5 = 251,2 €.", einheit="€", runden=1)["idee"] = "transfer|Fläche mal Preis"
B.zahl("flaeche", "sicherung", 3, "transfer", "anwenden",
       "Eine kreisförmige Tischplatte hat den Durchmesser 1,2 m. Wie groß ist ihre Fläche in cm²? Rechne mit π ≈ 3,14.",
       11304, "3,14 · 60 · 60",
       [(1.1304, "3,14 · 0,6 · 0,6", "in m² gerechnet, nicht in cm² umgerechnet"), (45216, "3,14 · 120 · 120", "den Durchmesser statt den Radius quadriert"), (22608, "3,14 · 60 · 120", "Radius und Durchmesser vermischt")],
       "Der Radius ist 1,2 m : 2 = 0,6 m = 60 cm. A = 3,14 · 60 · 60 = 11 304 cm². In m² wären es 1,1304 m².", einheit="cm²")["idee"] = "einheiten|m in cm umrechnen, dann quadrieren"

# ---------------- exakt ----------------
B.luecken("exakt", "test", 3, "rueckwaerts", None,
          "Der Rand einer runden Scheibe ist 14π cm lang. Wie groß ist der Radius der Scheibe, und wie groß ist ihr Flächeninhalt exakt?",
          "r = □ cm, A = □ · π cm²", [7, 49], ["14 : 2", "7 · 7"],
          [(1, 14, "14", "den Umfang als Radius genommen"), (1, 28, "14 · 2", "den Umfang verdoppelt statt halbiert"),
           (2, 14, "7 · 2", "mal 2 gerechnet statt mal sich selbst"), (2, 196, "14 · 14", "den Umfang quadriert")],
          "Umfang u = 2 · π · r = 14π, also 2r = 14 und r = 7 cm. Fläche A = π · r² = π · 7² = 49π cm².")["idee"] = "rueckwaerts|vom Umfang zum Radius zur Fläche"
B.luecken("exakt", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet die Fläche eines Kreises mit d = 12 cm. Das Ergebnis soll mit π angegeben werden, ohne zu runden.\nZeile 1: Der Durchmesser ist 12 cm.\nZeile 2: Der Radius ist die Hälfte davon: r = 6 cm.\nZeile 3: Dann ist A = π · 12² = 144π cm².\nZeile 4: Die Fläche ist also 144π cm².\n" + ZF + "wie groß ist A richtig?",
          "Fehler in Zeile □, richtig: A = □π cm²", [3, 36], ["3", "6 · 6"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort das falsche Ergebnis steht; der Fehler steckt schon in Zeile 3"), (2, 144, "12 · 12", "den Durchmesser statt den Radius quadriert"), (2, 72, "6 · 12", "Radius und Durchmesser vermischt")],
          "In die Fläche gehört der Radius, nicht der Durchmesser: A = π · r² = π · 6² = 36π cm². Zeile 1 und 2 stimmen, in Zeile 3 steht 12² statt 6².")["idee"] = "fehler|Fehler-Detektiv: Durchmesser statt Radius in der Fläche"
B.auswahl("exakt", "korrektur", 2, "darstellung", None,
          "Ein Kreis hat den Radius 6 cm. Welche Angabe ist sein Umfang, exakt angegeben?",
          ["12π cm", "37,7 cm", "6π cm", "36π cm"], 0,
          {1: "gerundet und mit π ≈ 3,14 gerechnet: nicht exakt", 2: "u = π · r statt 2 · π · r gerechnet", 3: "die Fläche statt den Umfang genommen"},
          "u = 2 · π · r = 2 · π · 6 cm = 12π cm. Exakt heißt: π bleibt als Zeichen stehen. 37,7 cm ist gerundet, 6π ist zu klein, 36π ist die Fläche.")["idee"] = "darstellung|exakte und gerundete Angabe unterscheiden"
B.zahl("exakt", "sicherung", 2, "parameter", None,
       "Der Radius eines Kreises wird von 4 cm auf 7 cm vergrößert. Um wie viel π cm² wächst der Flächeninhalt? Gib die Zahl vor π an.",
       33, "7 · 7 − 4 · 4",
       [(9, "3 · 3", "den Zuwachs des Radius quadriert"), (6, "2 · 3", "den Zuwachs des Radius verdoppelt"), (11, "7 + 4", "die Radien addiert")],
       "Vorher: π · 4² = 16π cm². Nachher: π · 7² = 49π cm². Der Zuwachs ist 49π − 16π = 33π cm².")["idee"] = "was_waere_wenn|Radius wächst: Fläche exakt vergleichen"
B.zahl("exakt", "sicherung", 3, "umkehr", None,
       "Ein Karussell hat den Radius 4 m. Ein Kind am Rand legt 120π m zurück. Wie viele ganze Umläufe ist es gefahren?",
       15, "120 : (2 · 4)",
       [(30, "120 : 4", "mit dem Radius statt mit dem Umfang 8π geteilt"), (7.5, "120 : 16", "durch das Quadrat des Radius geteilt"), (60, "120 : 2", "nur durch 2 geteilt")],
       "Eine Runde ist der Umfang: u = 2 · π · 4 = 8π m. Es sind 120π : 8π = 15 Runden.")["idee"] = "umkehr|vom Weg zur Zahl der Runden"

# ---------------- verstehen ----------------
B.luecken("verstehen", "test", 3, "parameter", None,
          "Der Umfang eines Kreises wird um 50 % größer. Die alte Kreisfläche war 400 cm². Wie groß ist die neue Fläche, und um wie viel Prozent ist sie gewachsen?",
          "neue Fläche: □ cm², Zuwachs: □ %", [900, 125], ["400 · 1,5 · 1,5", "(900 − 400) : 400 · 100"],
          [(1, 600, "400 · 1,5", "nur mit dem Faktor 1,5 gerechnet, nicht mit 1,5 · 1,5"), (1, 200, "400 · 0,5", "nur den Zuwachs des Umfangs auf die Fläche übertragen"),
           (2, 50, "50", "den Zuwachs des Umfangs übernommen"), (2, 225, "900 : 400 · 100", "den neuen Anteil statt den Zuwachs angegeben")],
          "Umfang 1,5-fach heißt: Der Radius ist 1,5-fach. Die Fläche wächst mit r², also auf das 1,5 · 1,5 = 2,25-Fache: 400 · 2,25 = 900 cm². Der Zuwachs ist 900 − 400 = 500 cm², das sind 500 : 400 = 125 %.")["idee"] = "parameter|Umfang um die Hälfte größer: Fläche in Prozent"
B.luecken("verstehen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind vergleicht zwei Kreise. Beim zweiten Kreis ist der Radius dreimal so groß.\nZeile 1: Der Radius wird dreimal so groß.\nZeile 2: Der Umfang wird dreimal so groß.\nZeile 3: Die Fläche wird auch dreimal so groß.\nZeile 4: Man braucht also dreimal so viel Farbe zum Ausmalen.\n" + ZF + "das Wievielfache wird die Fläche?",
          "Fehler in Zeile □, die Fläche wird das □-fache", [3, 9], ["3", "3 · 3"],
          [(1, 4, "4", "Zeile 4 gewählt, weil dort die falsche Folgerung steht; der Fehler steckt schon in Zeile 3"), (2, 6, "3 + 3", "addiert statt malgenommen"), (2, 27, "3 · 3 · 3", "mit r³ statt mit r² gerechnet")],
          "Der Umfang wächst mit r (dreifach). Die Fläche wächst mit r²: (3r)² = 9r², also das 9-Fache. Man braucht neunmal so viel Farbe.")["idee"] = "fehler|Fehler-Detektiv: Fläche wächst mit r²"
B.auswahl("verstehen", "korrektur", 2, "begruenden", "zwei_wege",
          "Eine große Pizza hat 40 cm Durchmesser, eine kleine 20 cm, beide sind gleich dick. Drei kleine kosten so viel wie eine große. Womit bekommt man für das Geld mehr Pizza?",
          ["Mit der großen, denn sie hat 400π cm², die drei kleinen zusammen nur 300π cm².", "Mit den drei kleinen, denn 3 · 20 cm = 60 cm ist mehr als 40 cm.",
           "Es ist gleich viel, denn der doppelte Durchmesser gibt die doppelte Fläche.", "Mit den drei kleinen, denn eine kleine hat 200π cm² und das ergibt zusammen mehr."], 0,
          {1: "die Durchmesser statt die Flächen verglichen", 2: "doppelter Durchmesser mit doppelter Fläche verwechselt", 3: "die Fläche der kleinen Pizza falsch berechnet (r = 10 gibt 100π)"},
          "Groß: r = 20 cm, A = π · 20² = 400π cm². Klein: r = 10 cm, A = π · 10² = 100π cm², drei Stück 300π cm². 400π ist mehr, also ist die große günstiger.")["idee"] = "zwei_wege|Pizzavergleich über die Fläche"
B.zahl("verstehen", "sicherung", 2, "transfer", None,
       "Kreis A hat den Umfang 40 cm, Kreis B hat den Umfang 120 cm. Wie viel Mal so groß ist die Fläche von B?",
       9, "(120 : 40) · (120 : 40)",
       [(3, "120 : 40", "den Faktor des Umfangs als Faktor der Fläche genommen"), (6, "3 · 2", "den Faktor 3 mit 2 malgenommen"), (27, "3 · 3 · 3", "mit r³ gerechnet")],
       "Der Umfang ist 3-mal so groß, also auch der Radius. Die Fläche wächst mit r²: 3 · 3 = 9. Die Fläche von B ist 9-mal so groß.")["idee"] = "zusammenhang|Umfang dreifach gibt Fläche neunfach"
B.luecken("verstehen", "sicherung", 3, "parameter", None,
          "Ein Kreis hat den Radius 5 cm. Sein Radius wird auf 10 cm verdoppelt. Wie viel π cm wächst der Umfang, und wie viel π cm² wächst die Fläche?",
          "Umfang: +□π cm, Fläche: +□π cm²", [10, 75], ["2 · 10 − 2 · 5", "10 · 10 − 5 · 5"],
          [(1, 5, "10 − 5", "nur den Zuwachs des Radius angegeben"), (1, 20, "2 · 10", "den neuen Umfang statt den Zuwachs angegeben"),
           (2, 25, "(10 − 5) · (10 − 5)", "den Zuwachs des Radius quadriert"), (2, 100, "10 · 10", "die neue Fläche statt den Zuwachs angegeben")],
          "Umfang: vorher 2π · 5 = 10π, nachher 2π · 10 = 20π. Der Zuwachs ist 10π cm. Fläche: vorher π · 25 = 25π, nachher π · 100 = 100π. Der Zuwachs ist 75π cm². Der Umfang verdoppelt sich, die Fläche vervierfacht sich.")["idee"] = "was_waere_wenn|Radius verdoppelt: Zuwachs von Umfang und Fläche"

# ---------------- sektor ----------------
B.luecken("sektor", "test", 3, "rueckwaerts", None,
          "Ein Kreisausschnitt hat den Radius 12 cm und den Bogen b = 6π cm. Wie groß ist der Mittelpunktswinkel α, und wie groß ist die Fläche des Ausschnitts exakt?",
          "α = □°, A = □π cm²", [90, 36], ["6 : 24 · 360", "90 : 360 · 144"],
          [(1, 180, "6 : 12 · 360", "den ganzen Umfang als π · r statt 2 · π · r angesetzt"), (1, 15, "6 : 144 · 360", "den Bogen mit der Fläche 144π statt mit dem Umfang 24π verglichen"),
           (2, 72, "180 : 360 · 144", "mit dem falschen Winkel 180° weitergerechnet"), (2, 144, "144", "die ganze Kreisfläche angegeben")],
          "Der ganze Umfang ist 2π · 12 = 24π cm. Der Bogen 6π ist 6 : 24 = 1/4 davon, also α = 1/4 · 360° = 90°. Die Fläche ist 1/4 von π · 12² = 144π, also 36π cm².")["idee"] = "rueckwaerts|vom Bogen zum Winkel zur Fläche"
B.luecken("sektor", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet den Bogen eines Kreisausschnitts mit r = 6 cm und α = 60°.\nZeile 1: 60° von 360° ist 1/6 des Kreises.\nZeile 2: Der Bogen ist b = 1/6 · π · 6 = π cm.\nZeile 3: Die Fläche ist A = 1/6 · π · 6² = 6π cm².\nZeile 4: Der Ausschnitt hat den Bogen π cm und die Fläche 6π cm².\n" + ZF + "wie groß ist b richtig? Gib die Zahl vor π an.",
          "Fehler in Zeile □, richtig: b = □π cm", [2, 2], ["2", "12 : 6"],
          [(1, 3, "3", "Zeile 3 gewählt, obwohl dort die Fläche richtig berechnet wird"), (2, 1, "6 : 6", "mit u = π · r statt u = 2 · π · r gerechnet"), (2, 12, "12", "den ganzen Umfang statt 1/6 davon angegeben")],
          "Der ganze Umfang ist 2 · π · 6 = 12π cm. Davon 1/6: b = 12π : 6 = 2π cm. In Zeile 2 fehlt der Faktor 2. Die Fläche in Zeile 3 stimmt: 1/6 · 36π = 6π.")["idee"] = "fehler|Fehler-Detektiv: für den Bogen den ganzen Umfang 2πr nehmen"
B.auswahl("sektor", "korrektur", 2, "umkehr", None,
          "Ein Kreisausschnitt hat 1/5 der Fläche des ganzen Kreises. Welchen Mittelpunktswinkel hat er?",
          ["72°", "20°", "36°", "180°"], 0,
          {1: "1/5 von 100 gerechnet statt von 360", 2: "durch 10 geteilt statt durch 5", 3: "den Anteil 1/5 mit 1/2 verwechselt"},
          "Ein ganzer Kreis hat 360°. 1/5 davon sind 360° : 5 = 72°. Der Anteil an der Fläche ist derselbe wie der Anteil am Winkel.")["idee"] = "umkehr|vom Anteil zum Winkel"
B.zahl("sektor", "sicherung", 2, "transfer", None,
       "Der Minutenzeiger einer Uhr ist 12 cm lang. Welche Fläche überstreicht er in 10 Minuten? Rechne mit π ≈ 3,14 und runde auf ganze cm².",
       75, "3,14 · 12 · 12 : 6",
       [(452, "3,14 · 12 · 12", "die ganze Kreisfläche angegeben", 0), (13, "3,14 · 12 · 12 · 10 : 360", "10 Minuten als 10° gerechnet", 0)],
       "In 60 Minuten dreht sich der Zeiger 360°, in 10 Minuten also 60° = 1/6 des Kreises. Fläche: 1/6 · 3,14 · 12 · 12 = 75,36 cm², gerundet 75 cm².", einheit="cm²", runden=0)["idee"] = "transfer|aus der Zeit den Winkel bestimmen"
B.zahl("sektor", "sicherung", 3, "rueckwaerts", None,
       "Ein Kreisausschnitt mit α = 40° hat die Fläche 8π cm². Wie groß ist die Fläche des ganzen Kreises? Gib die Zahl vor π an.",
       72, "8 : 40 · 360",
       [(320, "8 · 40", "mit dem Winkel malgenommen"), (2880, "8 · 360", "mit 360 malgenommen statt mit 360 : 40")],
       "40° von 360° ist 1/9 des Kreises. Der ganze Kreis ist 9-mal so groß wie der Ausschnitt: 9 · 8π = 72π cm².")["idee"] = "rueckwaerts|vom Ausschnitt zum ganzen Kreis"

# ---------------- zusammengesetzt ----------------
B.luecken("zusammengesetzt", "test", 3, "transfer", None,
          "Ein Kreisring hat den Außenradius 15 cm und den Innenradius 9 cm. Wie groß ist seine Fläche exakt, und wie viel Prozent der großen Kreisfläche sind das?",
          "A = □π cm², Anteil □ %", [144, 64], ["15 · 15 − 9 · 9", "(15 · 15 − 9 · 9) : (15 · 15) · 100"],
          [(1, 36, "(15 − 9) · (15 − 9)", "erst die Radien abgezogen, dann quadriert"), (1, 306, "15 · 15 + 9 · 9", "die Kreisflächen addiert statt abgezogen"),
           (2, 40, "(15 − 9) : 15 · 100", "die Radien statt der Flächen verglichen"), (2, 36, "9 · 9 : (15 · 15) · 100", "den Anteil des Innenkreises statt des Rings angegeben")],
          "Großer Kreis: π · 15² = 225π cm². Kleiner Kreis: π · 9² = 81π cm². Ring: 225π − 81π = 144π cm². Anteil: 144 : 225 = 0,64, also 64 %.")["idee"] = "transfer|Ring exakt und als Anteil"
B.luecken("zusammengesetzt", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind berechnet einen Kreisabschnitt: Viertelkreis mit r = 8 cm minus das Dreieck aus den beiden Radien (π ≈ 3,14).\nZeile 1: Viertelkreis: 3,14 · 8 · 8 : 4 = 50,24 cm².\nZeile 2: Dreieck: 8 · 8 = 64 cm².\nZeile 3: Abschnitt: 50,24 − 64 = −13,76 cm².\nZeile 4: Der Abschnitt hat also −13,76 cm².\n" + ZF + "wie groß ist das Dreieck richtig?",
          "Fehler in Zeile □, richtig: Dreieck □ cm²", [2, 32], ["2", "8 · 8 : 2"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das unmögliche Ergebnis steht; der Fehler steckt schon in Zeile 2"), (2, 64, "8 · 8", "nicht durch 2 geteilt"), (2, 16, "8 · 8 : 4", "durch 4 statt durch 2 geteilt")],
          "Das Dreieck hat die beiden Radien als Katheten, also die halbe Fläche eines Quadrats: 8 · 8 : 2 = 32 cm². Abschnitt: 50,24 − 32 = 18,24 cm². Eine negative Fläche kann es nicht geben.")["idee"] = "fehler|Fehler-Detektiv: Dreieck ist ein halbes Rechteck"
e = B.auswahl("zusammengesetzt", "korrektur", 2, "darstellung", "bruecke",
              "Das Bild zeigt einen Kreisring. Welcher Term gibt seinen Flächeninhalt an?",
              ["π · 9² − π · 5²", "π · (9 − 5)²", "π · 9² + π · 5²", "π · 9 · 5"], 0,
              {1: "erst die Radien abgezogen, dann quadriert", 2: "die Kreisflächen addiert statt abgezogen", 3: "die beiden Radien malgenommen"},
              "Ring = großer Kreis minus kleiner Kreis: Der große hat r = 9 cm, der kleine r = 5 cm. Also π · 9² − π · 5² = 81π − 25π = 56π cm².")
figur(e, {"typ": "figur", "punkte": {"M": [0, 0], "_P": [9, 0], "_Q": [0, 5]}, "linien": [["M", "_P", "R = 9 cm"], ["M", "_Q", "r = 5 cm"]], "kreise": [{"m": "M", "r": 9}, {"m": "M", "r": 5}]})
e["idee"] = "darstellung|Term zum Bild eines Kreisrings"
B.zahl("zusammengesetzt", "sicherung", 2, "transfer", None,
       "Ein runder Teich hat den Radius 3 m und ist von einem 1 m breiten Weg umgeben. Wie viele m² hat der Weg? Rechne mit π ≈ 3,14 und runde auf ganze m².",
       22, "3,14 · (4 · 4 − 3 · 3)",
       [(3, "3,14 · 1 · 1", "den Weg als Kreis mit Radius 1 m gerechnet", 0), (50, "3,14 · 4 · 4", "den ganzen Kreis mit Weg angegeben", 0), (28, "3,14 · 3 · 3", "nur die Teichfläche angegeben", 0)],
       "Außen: Radius 3 + 1 = 4 m. Weg = großer Kreis minus Teich: 3,14 · 4² − 3,14 · 3² = 50,24 − 28,26 = 21,98 m², gerundet 22 m².", einheit="m²", runden=0)["idee"] = "transfer|Weg um einen Teich"
B.zahl("zusammengesetzt", "sicherung", 3, "begruenden", None,
       "Eine Zielscheibe besteht aus einem inneren Kreis mit Radius 5 cm und einem Ring darum, der außen den Radius 10 cm hat. Wie viel Mal so groß wie die Fläche des inneren Kreises ist die Fläche des Rings allein?",
       3, "(10 · 10 − 5 · 5) : (5 · 5)",
       [(1, "1", "weil der Ring auch 5 cm breit ist"), (2, "10 : 5", "die Radien verglichen"), (4, "10 · 10 : (5 · 5)", "den ganzen äußeren Kreis statt den Ring verglichen")],
       "Mittlerer Kreis: π · 5² = 25π cm². Großer Kreis: π · 10² = 100π cm². Ring: 100π − 25π = 75π cm². 75π : 25π = 3. Der Ring ist 3-mal so groß wie der mittlere Kreis, obwohl er nur 5 cm breit ist.")["idee"] = "gegenbeispiel|gleich breit heißt nicht gleich groß"
