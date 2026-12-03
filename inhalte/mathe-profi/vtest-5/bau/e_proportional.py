from kern_erg import Bau

B = Bau("groessen.proportional_teil2", "M5 4 Größen und ihre Einheiten (proportionale Zuordnungen, Dreisatz)", {
    "erkennen": "Die Übungen prüfen, ob eine Zuordnung proportional ist: doppelte Menge, doppelter Wert, und zu 0 gehört 0.",
    "vervielfachen": "Die Übungen rechnen bei proportionalen Zuordnungen mit Malnehmen und Teilen auf beiden Seiten.",
    "pruefen": "Die Übungen prüfen Tabellen mit Preis : Menge und erkennen Rabatt.",
})
ZF = "In welcher Zeile steckt der erste Fehler, und "


def tab(e, idee, kopf, zeilen):
    e["idee"] = idee
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


# ---------------- erkennen ----------------
B.auswahl("erkennen", "test", 3, "begruenden", None,
          "Welche dieser Zuordnungen ist proportional?",
          ["Pizzen → Mehl: 0 Pizzen 0 g, 2 Pizzen 500 g, 3 Pizzen 750 g, 5 Pizzen 1 250 g.",
           "Karten → Preis: 0 Karten 0 €, 2 Karten 9 €, 4 Karten 18 €, 5 Karten 20 €.",
           "Zeit → Wasser: 0 min 5 l, 1 min 8 l, 2 min 11 l, 4 min 17 l.",
           "Seitenlänge eines Quadrats → Fläche: 0 cm 0 cm², 1 cm 1 cm², 2 cm 4 cm², 3 cm 9 cm²."],
          0,
          {1: "nur die ersten Paare geprüft: 2 Karten 9 € und 4 Karten 18 € passen, aber 5 Karten kosten 20 € und nicht 22,50 €",
           2: "gleichmäßiges Dazukommen mit proportional verwechselt: Zu 0 min gehören schon 5 l",
           3: "geglaubt, die Fläche wachse mit der Seite gleich schnell: Bei doppelter Seitenlänge ist die Fläche vierfach"},
          "Proportional heißt: doppelte Menge, doppelter Wert, und zu 0 gehört 0. Pizzen: Jede Pizza braucht 250 g, 2 Pizzen 500 g, 5 Pizzen 1 250 g. Das passt überall. Karten: 2 Karten 9 €, 4 Karten 18 €, aber 5 Karten 20 € und nicht 22,50 €. Wasser: Zu 0 min gehören 5 l, nicht 0 l. Quadrat: Die doppelte Seitenlänge 2 cm hat die Fläche 4 cm² und nicht 2 cm².")["idee"] = "erkennen|vier Zuordnungen mit Fallen prüfen, nur eine passt überall"
B.luecken("erkennen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Ein Kind prüft, ob die Zuordnung Stunden → Preis beim Tretboot proportional ist. Wer einsteigt, zahlt gleich 3 €, auch wenn er gar nicht fährt. Jede Stunde Fahrt kostet dann 2 € dazu.\n" +
          "Zeile 1: 1 Stunde kostet 3 € + 2 € = 5 €.\nZeile 2: 2 Stunden kosten 3 € + 4 € = 7 €.\nZeile 3: 7 € sind nicht 2 · 5 €, also nicht proportional.\nZeile 4: Bei 0 Stunden bezahlt man nichts, also 0 €.\n" + ZF + "wie viel Euro zahlt man, wenn man einsteigt und 0 Stunden fährt?",
          "Fehler in Zeile □, einsteigen und 0 Stunden fahren kostet □ €", [4, 3], ["4", "3"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort „nicht proportional“ steht; die Zeile stimmt aber"),
           (2, 0, "0", "die falsche Angabe aus Zeile 4 wiederholt"),
           (2, 2, "2", "den Preis für eine Stunde ohne das Einsteigen genommen")],
          "Zeile 4 ist falsch: Schon das Einsteigen kostet 3 €, auch wenn man gar nicht fährt. Zu 0 Stunden gehört hier nicht 0 €, sondern 3 €. Deshalb ist die Zuordnung nicht proportional.")["idee"] = "fehler|Fehler-Detektiv: Einsteigen kostet schon 3 €, 0 Stunden sind nicht 0 €"
B.auswahl("erkennen", "korrektur", 2, "begruenden", None,
          "Lena sagt: „1 Stunde kostet 3 €, 2 Stunden kosten 5 € und 3 Stunden 7 €. Es kommen immer 2 € dazu, also ist die Zuordnung Stunden → Preis proportional.“ Was stimmt?",
          ["Falsch, denn 2 Stunden kosten nicht das Doppelte von 1 Stunde: 5 € statt 6 €.",
           "Richtig, denn der Preis steigt bei jeder Stunde um denselben Betrag.",
           "Falsch, denn der Preis müsste von Stunde zu Stunde immer stärker steigen.",
           "Richtig, denn bei mehr Stunden ist der Preis höher."],
          0,
          {1: "gleichmäßiges Dazukommen mit proportional verwechselt",
           2: "eine Regel erfunden, nach der der Preis immer stärker steigen müsste",
           3: "nur auf „mehr Stunden, mehr Preis“ geachtet"},
          "Proportional heißt: doppelte Menge, doppelter Wert. 1 Stunde kostet 3 €, das Doppelte wären 6 €. 2 Stunden kosten aber 5 €. Auch wenn immer 2 € dazukommen, ist die Zuordnung nicht proportional.")["idee"] = "gegenmeinung|gleicher Zuwachs ist nicht dasselbe wie doppelt, doppelt"
tab(B.luecken("erkennen", "sicherung", 2, "darstellung", None,
              "Die Zuordnung Menge → Preis ist proportional. In der Tabelle fehlen zwei Preise. Welcher Preis gehört zu 0 kg, und welcher zu 2 kg?",
              "Preis bei 0 kg: □ €, Preis bei 2 kg: □ €", [0, 8], ["0", "4 · 2"],
              [(1, 4, "4", "den Preis von 1 kg für 0 kg genommen"),
               (2, 5, "4 + 1", "plus 1 statt doppelt gerechnet"),
               (2, 6, "12 : 2", "die Hälfte des Preises von 3 kg genommen statt von 4 € das Doppelte")],
              "Zu 0 kg gehört der Preis 0 €. 1 kg kostet 4 €, 2 kg sind das Doppelte: 4 € · 2 = 8 €. Probe: 3 kg kosten 12 €, das ist dreimal 4 €."), "darstellung|Tabelle einer proportionalen Zuordnung ergänzen",
    ["Menge in kg", "0", "1", "2", "3"], [["Preis in €", "?", "4", "?", "12"]])
B.luecken("erkennen", "sicherung", 3, "transfer", "anwenden",
          "Ein Läufer läuft gleichmäßig, immer gleich schnell. In 2 Minuten läuft er 400 m. Wie viele Meter läuft er in 0 Minuten und in 3 Minuten? Und wie viele Minuten braucht er für 1 200 m?",
          "0 Minuten: □ m, 3 Minuten: □ m, 1 200 m: □ Minuten", [0, 600, 6], ["0", "400 : 2 · 3", "1 200 : 400 · 2"],
          [(1, 400, "400", "die Strecke von 2 Minuten für 0 Minuten genommen"),
           (2, 1200, "400 · 3", "die Strecke von 2 Minuten mit 3 Minuten malgenommen"),
           (3, 3, "1 200 : 400", "nur den Faktor 3 genannt, nicht mit 2 Minuten malgenommen")],
          "In 0 Minuten läuft er 0 m. In 1 Minute läuft er die Hälfte von 400 m, also 200 m. In 3 Minuten sind es 200 m · 3 = 600 m. 1 200 m sind dreimal 400 m. Er braucht dreimal 2 Minuten, also 6 Minuten.")["idee"] = "transfer|Läufer mit gleichbleibendem Tempo: null, halbieren, vervielfachen"

# ---------------- vervielfachen ----------------
B.luecken("vervielfachen", "test", 3, "transfer", None,
          "Die Zuordnung Menge → Preis ist proportional. 6 kg kosten 9 €, und 10 kg kosten 15 €. Wie viel kosten 16 kg, und wie viele kg bekommt man für 30 €?",
          "16 kg kosten □ €, für 30 € bekommt man □ kg", [24, 20], ["9 + 15", "30 : 15 · 10"],
          [(1, 144, "9 · 16", "den Preis von 6 kg mit der Menge 16 malgenommen statt mit dem Faktor"),
           (1, 25, "9 + 16", "den Preis von 6 kg und die Menge 16 addiert"),
           (2, 25, "10 + 15", "bei 30 € die Einheiten vermischt: 10 kg plus 15 (€)"),
           (2, 2, "30 : 15", "nur den Faktor 2 genannt, nicht mit 10 kg malgenommen"),
           (2, 45, "30 · 3 : 2", "30 € mit dem Preis von 1 kg malgenommen statt durch ihn geteilt")],
          "Bei einer proportionalen Zuordnung darf man Mengen und Preise addieren und vervielfachen. 16 kg sind 6 kg + 10 kg: 9 € + 15 € = 24 €. 30 € sind 2 · 15 €, also sind es 2 · 10 kg = 20 kg. Probe: 1 kg kostet 1,50 €, 20 kg kosten 30 €.")["idee"] = "transfer|aus zwei Wertepaaren neue ableiten: Preis für 16 kg und Menge für 30 € selbst bestimmen"
B.luecken("vervielfachen", "korrektur", 2, "fehler", "fehler_detektiv",
          "Die Zuordnung Menge → Preis ist proportional. 3 Hefte kosten 6 €. Ein Kind berechnet den Preis von 12 Heften.\n" +
          "Zeile 1: 3 auf 12 Hefte: 12 − 3 = 9. Also mal 9.\nZeile 2: Der Preis wird auch mit 9 malgenommen.\nZeile 3: 6 € · 9 = 54 €.\nZeile 4: 12 Hefte kosten 54 €.\n" + ZF + "wie viel Euro kosten 12 Hefte richtig?",
          "Fehler in Zeile □, 12 Hefte kosten □ €", [1, 24], ["1", "6 · 12 : 3"],
          [(1, 3, "3", "Zeile 3 gewählt, weil dort das große Ergebnis entsteht; die Rechnung stimmt aber mit dem Faktor 9"),
           (2, 54, "6 · 9", "mit dem falschen Faktor 9 weitergerechnet"),
           (2, 15, "6 + 9", "die 9 als Zuwachs zum Preis addiert")],
          "Zeile 1 ist falsch: Um zu sehen, wievielmal so viele Hefte es sind, teilt man: 12 : 3 = 4. Die Menge wird mit 4 malgenommen, also auch der Preis: 6 € · 4 = 24 €.")["idee"] = "fehler|Fehler-Detektiv: der Faktor wird mit minus statt mit geteilt bestimmt"
B.zahl("vervielfachen", "korrektur", 2, "rueckwaerts", "umkehren",
       "Beim Kiosk kosten 4 Stifte 10 €. Der Preis ist proportional zur Zahl der Stifte. Wie viele Stifte bekommt man für 50 €?",
       20, "50 : 10 · 4",
       [(44, "4 + 50 − 10", "40 € mehr, also 40 Stifte mehr"),
        (5, "50 : 10", "nur den Faktor 5 genannt, nicht mit 4 Stiften malgenommen"),
        (200, "50 · 4", "den Preis mit der Zahl der Stifte malgenommen")],
       "Denkhilfe: Rückwärts heißt: Aus dem Preis auf die Menge schließen. Aus Mal wird Geteilt, aus Geteilt wird Mal. 50 € sind das Fünffache von 10 €: 50 : 10 = 5. Auf beiden Seiten dasselbe: Die Zahl der Stifte wird auch mit 5 malgenommen. 4 Stifte · 5 = 20 Stifte.")["idee"] = "umkehr|von der Zahl der Euro auf die Zahl der Stifte schließen"
B.auswahl("vervielfachen", "sicherung", 2, "begruenden", None,
          "Die Zuordnung Menge → Preis ist proportional. 5 Brötchen kosten 2 €. Ben rechnet: „10 Brötchen sind 5 mehr, also kosten sie 5 € mehr: 7 €.“ Warum stimmt das nicht?",
          ["Weil die 5 weiteren Brötchen auch nur 2 € kosten: Der Preis verdoppelt sich auf 4 €.",
           "Weil die Menge verdoppelt wird, muss man 2 € mit 5 malnehmen: Es sind 10 €.",
           "Weil der Preis bei größerer Menge sinkt: 10 Brötchen kosten weniger als 2 €.",
           "Weil Brötchen und Euro verschiedene Dinge sind, kann man hier den Preis nicht ausrechnen, auch nicht mit Malnehmen."],
          0,
          {1: "die Zahl der Brötchen statt des Faktors 2 zum Malnehmen genommen",
           2: "geglaubt, dass mehr Brötchen weniger kosten",
           3: "geglaubt, man dürfe Brötchen und Euro nicht in Beziehung setzen"},
          "10 Brötchen sind das Doppelte von 5 Brötchen. Auf beiden Seiten dasselbe: Der Preis wird auch verdoppelt, 2 € · 2 = 4 €. Ben hat die 5 zusätzlichen Brötchen mit 5 € bezahlt, sie kosten aber nur 2 €.")["idee"] = "begruenden|warum bei Brötchen nicht plus gerechnet wird"
B.luecken("vervielfachen", "sicherung", 3, "transfer", "anwenden",
          "Ein Zug fährt gleichmäßig. In 20 Minuten fährt er 30 km. Wie viele km fährt er in 1 Stunde? Wie viele Minuten braucht er für 15 km?",
          "In 1 Stunde: □ km, für 15 km: □ Minuten", [90, 10], ["30 · 3", "20 : 2"],
          [(1, 50, "30 + 20", "30 km und 20 Minuten addiert"),
           (1, 60, "20 · 3", "die Minuten der 3 Stücke gerechnet statt der km"),
           (2, 15, "30 : 2", "die Hälfte der 30 km genommen, nicht die Hälfte der 20 Minuten"),
           (2, 35, "20 + 15", "Minuten und km addiert")],
          "1 Stunde sind 60 Minuten, also dreimal 20 Minuten. Der Zug fährt dreimal 30 km, das sind 90 km. 15 km sind die Hälfte von 30 km. Er braucht auch die Hälfte der Zeit: 20 Minuten : 2 = 10 Minuten.")["idee"] = "transfer|Zug mit gleichbleibendem Tempo: vervielfachen und halbieren"

# ---------------- pruefen ----------------
tab(B.auswahl("pruefen", "test", 3, "begruenden", None,
              "In der Tabelle fehlt der Preis für 6 kg. Kann man ihn so wählen, dass die Zuordnung proportional ist?",
              ["Ja, mit 18 €, denn bei 2, 8 und 12 kg kommen immer 3 € je kg heraus.",
               "Ja, mit 15 €, denn 15 € liegt genau in der Mitte zwischen 6 € und 24 €.",
               "Nein, denn 6 € und 24 € sind verschieden, also ist die Zuordnung nicht proportional.",
               "Das kann man nicht sagen, denn in der Tabelle fehlt ja der Preis für 6 kg."],
              0,
              {1: "den Mittelwert der Preise genommen, obwohl 6 kg nicht in der Mitte von 2 kg und 8 kg liegen",
               2: "nur die Preise verglichen und nicht Preis : Menge geprüft",
               3: "geglaubt, mit einer fehlenden Zahl lasse sich nichts prüfen, obwohl die anderen Spalten schon einen Faktor zeigen"},
              "Prüfe Preis : Menge in den Spalten mit bekannten Preisen: 6 € : 2 = 3 €, 24 € : 8 = 3 €, 36 € : 12 = 3 €. Überall kommt 3 € je kg heraus. Dann gehört zu 6 kg der Preis 6 · 3 € = 18 €. Die Mitte der Preise (15 €) passt nicht, denn 6 kg liegt nicht in der Mitte von 2 kg und 8 kg."), "begruenden|erst prüfen, ob die Zuordnung proportional sein kann, dann den fehlenden Preis bestimmen",
    ["Menge in kg", "2", "6", "8", "12"], [["Preis in €", "6", "?", "24", "36"]])
B.luecken("pruefen", "korrektur", 2, "fehler", "fehler_detektiv",
              "Ein Kind prüft, ob Preis : Menge immer gleich ist: 2 kg kosten 6 €, 5 kg kosten 20 €, 8 kg kosten 24 €.\n" +
              "Zeile 1: 6 € : 2 = 3 €.\nZeile 2: 20 € : 5 = 4 €.\nZeile 3: 24 € : 8 = 3 €.\nZeile 4: Zweimal 3 €, also ist es proportional.\nDie Rechnungen in den Zeilen 1 bis 3 stimmen. In welcher Zeile steht ein falscher Schluss, und wie viel Euro müssten 5 kg kosten, damit die Zuordnung proportional ist?",
              "Fehler in Zeile □, 5 kg müssten □ € kosten", [4, 15], ["4", "5 · 3"],
              [(1, 2, "2", "Zeile 2 gewählt, weil dort 4 € statt 3 € steht; die Rechnung 20 : 5 = 4 stimmt aber"),
               (2, 20, "20", "den Preis von 5 kg genommen"),
               (2, 5, "5", "die Menge 5 kg als Preis genommen")],
              "Zeile 4 ist falsch: Zwei gleiche Ergebnisse genügen nicht. Bei 5 kg kommt 4 € heraus, nicht 3 €. Die Zuordnung ist nicht proportional. Mit 3 € für 1 kg müssten 5 kg 5 · 3 € = 15 € kosten.")["idee"] = "fehler|Fehler-Detektiv: zwei gleiche Spalten reichen nicht"
tab(B.zahl("pruefen", "korrektur", 2, "parameter", None,
           "Die Tabelle zeigt die Preise eines Händlers. Bei 8 kg gibt es Rabatt. Ohne Rabatt würde 1 kg so viel kosten wie bei 2 kg und 5 kg. Wie viel Euro spart man bei 8 kg?",
           4, "8 · 6 : 2 − 20",
           [(24, "8 · 6 : 2", "den Preis ohne Rabatt als Ersparnis genommen"),
            (20, "20", "den Preis mit Rabatt als Ersparnis genommen")],
           "Ohne Rabatt kostet 1 kg: 6 € : 2 = 3 €. Für 8 kg wären es 8 · 3 € = 24 €. Mit Rabatt sind es 20 €. Man spart 24 € − 20 € = 4 €."), "was_waere_wenn|Preis ohne Rabatt berechnen und mit dem Rabattpreis vergleichen",
    ["Menge in kg", "2", "5", "8"], [["Preis in €", "6", "15", "20"]])
B.auswahl("pruefen", "sicherung", 2, "begruenden", None,
          "Händler A verlangt: 5 kg 10 €, 10 kg 20 €, 15 kg 30 €. Händler B verlangt: 5 kg 10 €, 10 kg 19 €, 15 kg 27 €. Bei wem gibt es einen Rabatt?",
          ["Nur bei B, denn 19 € : 10 und 27 € : 15 sind weniger als 2 €.",
           "Nur bei A, denn dort kostet 1 kg ab 10 kg weniger.",
           "Bei beiden, denn bei beiden ist 1 kg ab 10 kg billiger als bei 5 kg.",
           "Bei keinem, denn bei beiden kostet 1 kg bei 5 kg gleich viel, und nur das zählt."],
          0,
          {1: "die beiden Händler vertauscht",
           2: "für A nicht gerechnet: dort kostet 1 kg überall 2 €",
           3: "nur die erste Spalte verglichen und die anderen nicht geprüft"},
          "Händler A: 10 € : 5 = 2 €, 20 € : 10 = 2 €, 30 € : 15 = 2 €. Überall 2 € für 1 kg, also kein Rabatt. Händler B: 10 € : 5 = 2 €, aber 19 € : 10 = 1,90 € und 27 € : 15 = 1,80 €. Bei B wird 1 kg billiger, das ist Rabatt.")["idee"] = "vergleich|zwei Händler mit Preis : Menge prüfen"
B.luecken("pruefen", "sicherung", 3, "transfer", "anwenden",
          "In einer proportionalen Tabelle gehört zur Menge 6 der Preis 18 €. Welcher Preis gehört zur Menge 4? Zu welcher Menge gehört der Preis 30 €?",
          "Menge 4: □ €, Preis 30 €: Menge □", [12, 10], ["18 : 6 · 4", "30 : 18 · 6"],
          [(1, 16, "18 − 2", "2 weniger Menge, also 2 € weniger"),
           (1, 22, "18 + 4", "die Menge 4 zum Preis addiert"),
           (2, 18, "6 + 30 − 18", "12 € mehr, also 12 weniger Menge dazu: 6 + 12"),
           (2, 12, "30 − 18", "den Unterschied der Preise als Menge genommen")],
          "Preis : Menge in der gegebenen Spalte: 18 € : 6 = 3 €. Für 4 kg: 4 · 3 € = 12 €. Für 30 €: 30 : 3 = 10. Es ist die Menge 10. Probe: 10 · 3 € = 30 €.")["idee"] = "transfer|Preis für 1 kg bestimmen und in beide Richtungen nutzen"

# Etappe „begriff“ (erkennen und pruefen gehören beide zur Teilfähigkeit begriff): Test ist VT5-046 (pruefen); die fünf Aufgaben der Lernkarte erkennen sind Vorrat.
for _e in B.liste:
    if _e["lernkarte"] == "erkennen":
        _e["vorrat"] = True
        _e["vorrat_grund"] = "Etappe begriff: Test ist VT5-046 (pruefen, mit fehlendem Wert und Fallen); die Aufgaben der Lernkarte erkennen (VT5-036 bis 040) bleiben Vorrat und kommen nicht ins Einspielpaket"
