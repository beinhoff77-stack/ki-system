from kern_erg import Bau

B = Bau("bruch.brueche", "M6 1 Rationale Zahlen (Brüche und Anteile)", {
    "bruchteil_von": "Die Übungen berechnen einen Bruchteil einer Größe: durch den Nenner, mal den Zähler.",
    "anteil_bestimmen": "Die Übungen schreiben einen Teil vom Ganzen als Bruch und kürzen ihn.",
    "ganzes_bestimmen": "Die Übungen rechnen vom bekannten Teil rückwärts auf das Ganze: durch den Zähler, mal den Nenner.",
    "erweitern": "Die Übungen erweitern Brüche mit derselben Zahl in Zähler und Nenner.",
    "ggt": "Die Übungen suchen den größten gemeinsamen Teiler zweier Zahlen mit Teilerlisten.",
    "kuerzen": "Die Übungen kürzen Brüche vollständig.",
    "verhaeltnis_kuerzen": "Die Übungen kürzen Verhältnisse und stellen vorher gleiche Einheiten her.",
    "gleichwertig": "Die Übungen suchen gleichwertige Verhältnisse durch Malnehmen beider Zahlen.",
    "gemischte_zahlen": "Die Übungen wandeln gemischte Zahlen und unechte Brüche ineinander um.",
    "kgv": "Die Übungen suchen das kleinste gemeinsame Vielfache zweier Zahlen.",
    "vergleichen": "Die Übungen vergleichen Brüche über den Hauptnenner.",
    "zahlenstrahl": "Die Übungen tragen Brüche am Zahlenstrahl ein und lesen sie ab.",
    "zahlbereiche": "Die Übungen ordnen positive und negative Brüche und deuten Brüche als Quotient.",
    "verstehen": "Die Übungen prüfen Aussagen über Brüche mit Gegenbeispielen.",
})


def I(e, idee):
    e["idee"] = idee
    return e


def tab(e, kopf, zeilen):
    e["aufgabe"]["f"]["grafik"] = {"typ": "tabelle", "kopf": kopf, "zeilen": zeilen}
    return e


ZF = "In welcher Zeile steckt der erste Fehler, und "

# ---------------- bruchteil_von (VT8-001 bis 005) ----------------
I(B.luecken("bruchteil_von", "test", 3, "umkehr", "umkehren",
    "Aus 56 kg Mehl nimmt ein Kind einen Bruchteil mit dem Nenner 8 und erhält 35 kg. Wie heißt der Zähler? Wie viele Kilogramm Mehl bleiben übrig?",
    "Zähler: □, übrig: □ kg", [5, 21], ["35 : (56 : 8)", "56 - 35"],
    [(1, 35, "35", "die erhaltene Menge als Zähler genommen"), (1, 7, "56 : 8", "nur den Wert eines Achtels genannt"),
     (2, 35, "35", "die genommene Menge als Rest genannt"), (2, 7, "56 : 8", "nur den Wert eines Achtels als Rest genannt")],
    "Ein Achtel von 56 kg ist 56 : 8 = 7 kg. 35 kg sind 35 : 7 = 5 solche Teile: Der Zähler ist 5. Übrig bleiben 56 - 35 = 21 kg."),
  "umkehr|Zähler aus dem Ergebnis bestimmen")
I(B.luecken("bruchteil_von", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind soll 3/4 von 36 m berechnen.\nZeile 1: Der Zähler ist 3, also rechne ich 36 : 3 = 12.\nZeile 2: Der Nenner ist 4, also rechne ich 12 · 4 = 48.\nZeile 3: 3/4 von 36 m sind 48 m.\n" + ZF + "wie viele Meter sind 3/4 von 36 m richtig?",
    "Fehler in Zeile □, richtig sind □ m", [1, 27], ["1", "36 : 4 · 3"],
    [(1, 2, "2", "Zeile 2 gewählt, aber dort ist nur die Folge des ersten Fehlers"),
     (2, 48, "36 : 3 · 4", "Zähler und Nenner vertauscht"),
     (2, 12, "36 : 3", "nur durch den Zähler geteilt")],
    "Zeile 1 ist falsch: Durch den Nenner 4 wird geteilt, nicht durch den Zähler. 36 : 4 = 9, dann 3 · 9 = 27. Die Probe zeigt es: 48 m wären mehr als die ganzen 36 m."),
  "fehler|Zähler und Nenner vertauscht")
I(B.auswahl("bruchteil_von", "korrektur", 2, "begruenden", None,
    "Tom rechnet 5/6 von 48 Kindern und erhält 58 Kinder. Woran siehst du sofort, dass das nicht stimmen kann?",
    ["Es kann nicht stimmen, denn 58 ist mehr als das Ganze von 48.",
     "Es kann nicht stimmen, denn 58 steht nicht in der Sechserreihe.",
     "Es kann nicht stimmen, denn 5/6 von einer Zahl ist immer genau 5.",
     "Es kann nicht stimmen, denn bei 48 Kindern muss man durch 5 teilen."],
    0, {1: "nur die Sechserreihe beachtet; das Ergebnis muss dort nicht stehen",
        2: "den Zähler 5 selbst für das Ergebnis gehalten",
        3: "durch den Zähler statt durch den Nenner geteilt"},
    "Ein Bruchteil kleiner als 1 ist weniger als das Ganze. 5/6 von 48 sind weniger als 48 Kinder. 48 : 6 = 8, 5 · 8 = 40 Kinder."),
  "begruenden|Plausibilität: Bruchteil kleiner als das Ganze")
I(B.luecken("bruchteil_von", "sicherung", 3, "transfer", "anwenden",
    "Ein Päckchen hat 60 Sammelkarten. Mia bekommt 1/4 aller Karten, Jan bekommt 1/3 aller Karten. Lea bekommt alle Karten, die nach Mia und Jan übrig bleiben. Wie viele Karten bekommt Mia, und wie viele bleiben für Lea?",
    "Mia: □ Karten, Lea: □ Karten", [15, 25], ["60 : 4", "60 - 60 : 4 - 60 : 3"],
    [(1, 20, "60 : 3", "Jans Bruchteil 1/3 statt Mias 1/4 berechnet"),
     (2, 45, "60 - 60 : 4", "nur Mias Karten abgezogen, Jans vergessen"),
     (2, 40, "60 - 60 : 3", "nur Jans Karten abgezogen, Mias vergessen")],
    "Mia: 60 : 4 = 15 Karten. Jan: 60 : 3 = 20 Karten. Zusammen 15 + 20 = 35 Karten. Für Lea bleiben 60 - 35 = 25 Karten."),
  "transfer|zwei Bruchteile und der Rest")
I(B.zahl("bruchteil_von", "sicherung", 3, "parameter", None,
    "Ein Verein hat 60 Mitglieder, 2/5 davon sind unter 12 Jahre alt. Nächstes Jahr hat der Verein 15 Mitglieder mehr, und 2/5 bleiben unter 12. Um wie viele Kinder unter 12 Jahren ist die Zahl dann größer als heute (nur dieser Unterschied)?",
    6, "(60 + 15) : 5 · 2 - 60 : 5 · 2",
    [(30, "(60 + 15) : 5 · 2", "die neue Zahl genannt, nicht den Unterschied"), (24, "60 : 5 · 2", "die heutige Zahl genannt"), (15, "15", "die neuen Mitglieder als Unterschied genommen")],
    "Heute: 60 : 5 · 2 = 24 Kinder. Nächstes Jahr: 75 : 5 · 2 = 30 Kinder. Unterschied 30 - 24 = 6."),
  "parameter|Ganzes wächst, Bruchteil bleibt")

# ---------------- anteil_bestimmen (VT8-006 bis 010) ----------------
I(B.luecken("anteil_bestimmen", "test", 3, "transfer", "anwenden",
    "In einer Klasse sind 28 Kinder, davon 12 Mädchen. Von den Jungen spielen 4 Fußball. Welcher Anteil der Klasse sind Jungen? Welcher Anteil von diesen Jungen (nicht von der ganzen Klasse) spielt Fußball? Schreibe beide Brüche so einfach wie möglich (Zähler und Nenner durch dieselbe Zahl teilen, bis es nicht mehr geht).",
    "Jungen: □/□ der Klasse, Fußballer: □/□ der Jungen", [4, 7, 1, 4], ["(28 - 12) : 4", "28 : 4", "4 : 4", "(28 - 12) : 4"],
    [(1, 3, "12 : 4", "den Anteil der Mädchen (12/28) gekürzt"),
     (2, 3, "12 : 4", "Nenner der Mädchen-Anteils genommen"),
     (3, 2, "4 : 2", "nur durch 2 gekürzt (4/16 = 2/8)"),
     (4, 7, "28 : 4", "4 Fußballer auf 28 Kinder bezogen (4/28 = 1/7)")],
    "Jungen: 28 - 12 = 16. Anteil der Klasse: 16/28 = 4/7 (durch 4 gekürzt). Fußballer unter den Jungen: 4 von 16 = 4/16 = 1/4, denn das Ganze sind hier die 16 Jungen."),
  "transfer|das Ganze wechselt: Klasse, dann Jungen")
I(B.luecken("anteil_bestimmen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Von 20 Kindern fahren 15 mit dem Bus. Ein Kind soll den Anteil der Kinder bestimmen, die NICHT mit dem Bus fahren.\nZeile 1: Es fahren 20 - 15 = 5 Kinder nicht mit dem Bus.\nZeile 2: Der Anteil ist Ganzes durch Teil, also 20/5.\nZeile 3: 20/5 = 4/1.\nZeile 4: Der Anteil ist 4.\n" + ZF + "welcher Anteil ist richtig? Kürze ihn, so weit es geht.",
    "Fehler in Zeile □, richtiger Anteil □/□", [2, 1, 4], ["2", "5 : 5", "20 : 5"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie rechnet nur korrekt weiter"),
     (2, 5, "5", "den Teil ohne Kürzen genommen (5/20)"),
     (3, 5, "20 : 4", "den Nenner nach dem Kürzen falsch gebildet")],
    "Zeile 2 ist falsch: Der Teil kommt in den Zähler, das Ganze in den Nenner. 5/20 durch 5 gekürzt ist 1/4. Ein Anteil kann nicht 4 sein, denn er ist weniger als das Ganze."),
  "fehler|Zähler und Nenner vertauscht")
I(B.auswahl("anteil_bestimmen", "korrektur", 2, "begruenden", None,
    "In der 6a fahren 10 von 25 Kindern mit dem Rad, in der 6b 12 von 30 Kindern. Ina sagt: „In der 6b ist der Anteil größer, weil 12 mehr ist als 10.“ Was stimmt?",
    ["Falsch, denn beide Anteile ergeben gekürzt 2/5.",
     "Richtig, denn 12 Radfahrer sind mehr als 10 Radfahrer.",
     "Falsch, denn die 6a hat weniger Kinder und deshalb den größeren Anteil.",
     "Richtig, denn der größere Zähler entscheidet immer über den Anteil."],
    0, {1: "nur die Zahl der Radfahrer verglichen, nicht ihr Anteil am Ganzen",
        2: "weniger Kinder mit größerem Anteil gleichgesetzt",
        3: "geglaubt, der Zähler allein entscheidet"},
    "10/25 = 2/5 (durch 5 gekürzt) und 12/30 = 2/5 (durch 6 gekürzt). Die Anteile sind gleich groß, obwohl die 6b mehr Radfahrer hat."),
  "begruenden|gleicher Anteil bei verschiedenen Zahlen")
I(B.zahl("anteil_bestimmen", "sicherung", 2, "umkehr", "umkehren",
    "Von 56 Murmeln in einer Dose sind rote Murmeln. Der Anteil der roten Murmeln ist 3/8. Wie viele rote Murmeln sind es?",
    21, "56 : 8 · 3",
    [(168, "56 · 3", "das Ganze mit dem Zähler malgenommen"), (7, "56 : 8", "nur ein Achtel berechnet")],
    "Ein Achtel von 56 ist 7. Drei Achtel sind 3 · 7 = 21 Murmeln. Probe: 21 von 56 gekürzt durch 7 ergibt 3/8."),
  "umkehr|vom Anteil zurück zum Teil")
tab(I(B.luecken("anteil_bestimmen", "sicherung", 2, "darstellung", "bruecke",
    "Die Tabelle zeigt, wie viele Früchte im Obstkorb liegen. Welcher Anteil sind Birnen? Welcher Anteil sind Äpfel und Bananen zusammen? Schreibe beide Brüche so einfach wie möglich (Zähler und Nenner durch dieselbe Zahl teilen, bis es nicht mehr geht).",
    "Birnen: □/□, Äpfel und Bananen: □/□", [3, 10, 1, 3], ["9 : 3", "30 : 3", "(6 + 4) : 10", "30 : 10"],
    [(1, 9, "9", "den Anteil nicht gekürzt (9/30)"), (2, 30, "30", "den Anteil nicht gekürzt (9/30)"),
     (3, 10, "6 + 4", "die Früchte nicht durch das Ganze bezogen (10/30 nicht gekürzt)"),
     (4, 20, "30 - 10", "die anderen Früchte als Nenner genommen")],
    "Alle Früchte: 6 + 9 + 4 + 11 = 30. Birnen: 9/30 = 3/10. Äpfel und Bananen: 6 + 4 = 10, also 10/30 = 1/3."),
  "darstellung|Anteile aus einer Tabelle"), ["Obst", "Äpfel", "Birnen", "Bananen", "Orangen"], [["Anzahl", "6", "9", "4", "11"]])

# ---------------- ganzes_bestimmen (VT8-011 bis 015) ----------------
I(B.luecken("ganzes_bestimmen", "test", 3, "rueckwaerts", None,
    "Ein Tank ist zu 3/5 gefüllt. Darin sind 54 Liter. Wie viele Liter passen in den ganzen Tank, und wie viele Liter fehlen noch bis zum vollen Tank?",
    "Der Tank fasst □ Liter, es fehlen □ Liter", [90, 36], ["54 : 3 · 5", "54 : 3 · 5 - 54"],
    [(1, 108, "54 : 3 · 6", "mit dem falschen Nenner 6 gerechnet"), (1, 18, "54 : 3", "nur den Wert eines Fünftels als Ganzes genannt"),
     (2, 54, "54", "die vorhandenen 54 Liter als fehlend genannt"), (2, 18, "54 : 3", "nur den Wert eines Fünftels genannt")],
    "Drei Fünftel sind 54 Liter, ein Fünftel ist 54 : 3 = 18 Liter. Der ganze Tank hat 5 Fünftel: 5 · 18 = 90 Liter. Es fehlen 2 Fünftel: 2 · 18 = 36 Liter, oder 90 - 54 = 36."),
  "rueckwaerts|Ganzes und Rest")
I(B.luecken("ganzes_bestimmen", "korrektur", 2, "fehler", "fehler_detektiv",
    "2/5 einer Strecke sind 18 m. Ein Kind will die ganze Strecke berechnen.\nZeile 1: Zwei Fünftel sind 18 m.\nZeile 2: Ein Fünftel ist 18 · 2 = 36 m.\nZeile 3: Die ganze Strecke hat 5 Fünftel: 36 · 5 = 180 m.\n" + ZF + "wie lang ist die ganze Strecke richtig?",
    "Fehler in Zeile □, die Strecke ist □ m lang", [2, 45], ["2", "18 : 2 · 5"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie rechnet mit dem Fehler weiter"), (2, 180, "36 · 5", "mit dem Fehler weitergerechnet"), (2, 90, "18 · 5", "den Teil einfach mit dem Nenner malgenommen")],
    "Zeile 2 ist falsch: Für ein Fünftel teilt man durch den Zähler: 18 : 2 = 9 m. Die ganze Strecke: 9 · 5 = 45 m. Probe: 2/5 von 45 sind 18."),
  "fehler|mal statt geteilt beim Zähler")
I(B.auswahl("ganzes_bestimmen", "korrektur", 2, "begruenden", None,
    "„3/4 einer Wanderung sind 12 km.“ Ben rechnet für die ganze Wanderung 12 · 3 : 4 = 9 km. Warum kann das nicht stimmen?",
    ["Die ganze Wanderung ist mehr als 12 km, denn 12 km sind nur 3/4 davon.",
     "Die ganze Wanderung ist 12 km, denn die Angabe zeigt schon alles.",
     "Die ganze Wanderung ist 9 km, denn man muss immer mit dem Zähler malnehmen.",
     "Die ganze Wanderung ist weniger als 12 km, denn Brüche machen Zahlen kleiner."],
    0, {1: "Teil und Ganzes gleichgesetzt", 2: "den Fehler für richtig gehalten", 3: "gedacht, Brüche machen immer kleiner, auch rückwärts"},
    "12 km sind erst 3/4. Das Ganze muss größer sein. Rückwärts: 12 : 3 = 4 km für ein Viertel, 4 · 4 = 16 km für das Ganze."),
  "begruenden|Ergebnis muss größer als der Teil sein")
I(B.zahl("ganzes_bestimmen", "sicherung", 3, "transfer", "anwenden",
    "3/10 des Preises einer Jacke sind 27 €. Wie viel Euro kosten 7/10 des Preises?",
    63, "27 : 3 · 7",
    [(90, "27 : 3 · 10", "den ganzen Preis genannt"), (81, "27 · 3", "den Teil mit dem Zähler malgenommen"), (9, "27 : 3", "nur den Preis von 1/10 genannt")],
    "Ein Zehntel kostet 27 : 3 = 9 €. Sieben Zehntel kosten 7 · 9 = 63 €."),
  "transfer|anderen Bruchteil über das Ganze finden")
I(B.zahl("ganzes_bestimmen", "sicherung", 2, "umkehr", "verfahren_waehlen",
    "Im Schwimmbecken sind 5/8 der Plätze am Rand belegt, das sind 35 Plätze. Wie viele Plätze hat das Becken insgesamt?",
    56, "35 : 5 · 8",
    [(280, "35 · 8", "den Teil nur mit dem Nenner malgenommen"), (43, "35 + 8", "Nenner addiert"), (7, "35 : 5", "nur den Wert eines Achtels genannt")],
    "Fünf Achtel sind 35 Plätze. Ein Achtel sind 35 : 5 = 7 Plätze. Alle 8 Achtel: 8 · 7 = 56 Plätze."),
  "umkehr|passendes Verfahren: Ganzes statt Bruchteil")

# ---------------- erweitern (VT8-016 bis 020) ----------------
I(B.luecken("erweitern", "test", 3, "rueckwaerts", None,
    "Ein Bruch wurde mit 6 erweitert. Danach heißt er 30/42. Wie hieß der Bruch vorher? Der ursprüngliche Bruch soll jetzt so erweitert werden, dass der Nenner 63 wird. Mit welcher Zahl muss man erweitern, und wie heißt dann der Zähler?",
    "Vorher: □/□, erweitert mit □, neuer Zähler: □", [5, 7, 9, 45], ["30 : 6", "42 : 6", "63 : 7", "5 · 9"],
    [(1, 24, "30 - 6", "6 vom Zähler abgezogen"), (2, 36, "42 - 6", "6 vom Nenner abgezogen"),
     (3, 6, "6", "wieder mit 6 erweitert"), (3, 56, "63 - 7", "den Nenner abgezogen statt geteilt"), (4, 63, "63", "den neuen Nenner als Zähler genannt")],
    "Rückwärts: 30 : 6 = 5 und 42 : 6 = 7, vorher 5/7. Von 7 nach 63 gilt mal 9 (7 · 9 = 63). Der Zähler wird mit 9 malgenommen: 5 · 9 = 45. Also 5/7 = 45/63."),
  "rueckwaerts|Erweitern rückgängig machen und weiter erweitern")
I(B.luecken("erweitern", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind erweitert 3/8 mit 4.\nZeile 1: Ich erweitere 3/8 mit 4.\nZeile 2: Der Nenner: 8 · 4 = 32.\nZeile 3: Der Zähler: 3 + 4 = 7.\nZeile 4: Also ist 3/8 = 7/32.\n" + ZF + "wie heißt der richtige Zähler?",
    "Fehler in Zeile □, der richtige Zähler ist □", [3, 12], ["3", "3 · 4"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie übernimmt nur den Fehler"), (2, 7, "3 + 4", "zum Zähler addiert statt malgenommen"), (2, 32, "8 · 4", "den neuen Nenner als Zähler genannt")],
    "Zeile 3 ist falsch: Zähler und Nenner werden mit derselben Zahl malgenommen. 3 · 4 = 12, also 3/8 = 12/32."),
  "fehler|addiert statt malgenommen")
I(B.auswahl("erweitern", "korrektur", 2, "begruenden", None,
    "Vier Kinder erweitern 2/5 so, dass der Nenner 20 wird. Wer hat richtig erweitert?",
    ["Ina: 8/20, denn 5 · 4 = 20 und 2 · 4 = 8.",
     "Ben: 17/20, denn 5 + 15 = 20 und 2 + 15 = 17.",
     "Paul: 2/20, denn nur der Nenner muss sich ändern.",
     "Lara: 10/20, denn 20 : 2 = 10."],
    0, {1: "zu Zähler und Nenner dieselbe Zahl addiert", 2: "nur den Nenner verändert", 3: "den neuen Nenner durch den Zähler geteilt"},
    "Von 5 nach 20 gilt mal 4. Auch der Zähler wird mit 4 malgenommen: 2 · 4 = 8. Also 2/5 = 8/20."),
  "begruenden|vier Wege zum Nenner 20")
I(B.zahl("erweitern", "sicherung", 2, "transfer", "anwenden",
    "Ein Zaun besteht aus 7 gleich breiten Latten, 3 davon sind gestrichen. Jede Latte wird später in 5 schmale Latten gesägt. Wie viele schmale Latten sind danach gestrichen?",
    15, "3 · 5",
    [(8, "3 + 5", "5 addiert statt malgenommen"), (35, "7 · 5", "alle schmalen Latten statt der gestrichenen genannt"), (21, "7 · 3", "mit der Zahl der gestrichenen Latten malgenommen")],
    "Jede Latte wird fünfmal so viele: 3 · 5 = 15 schmale Latten sind gestrichen. Es ist 3/7 = 15/35."),
  "transfer|Latten werden zersägt")
tab(I(B.luecken("erweitern", "sicherung", 2, "darstellung", "bruecke",
    "Alle Brüche in der Tabelle sind gleich 2/3. Die Zähler und Nenner stehen in zwei Zeilen. Ergänze die drei fehlenden Zahlen in der Reihenfolge der Felder.",
    "Nenner von Bruch 2: □, Zähler von Bruch 3: □, Nenner von Bruch 4: □", [9, 12, 21], ["3 · 3", "18 : 3 · 2", "14 : 2 · 3"],
    [(1, 6, "6", "den Zähler vom Bruch daneben übernommen"), (2, 18, "18", "den Nenner statt des Zählers genannt"), (3, 14, "14", "den Zähler statt des Nenners genannt")],
    "6/? = 2/3: 6 : 2 = 3, also Nenner 9. ?/18 = 2/3: 18 : 3 = 6, also Zähler 12. 14/? = 2/3: 14 : 2 = 7, also Nenner 21."),
  "darstellung|fehlende Zahlen in gleichwertigen Brüchen"),
  ["", "Bruch 1", "Bruch 2", "Bruch 3", "Bruch 4"], [["Zähler", "2", "6", "?", "14"], ["Nenner", "3", "?", "18", "?"]])

# ---------------- ggt (VT8-021 bis 025) ----------------
I(B.luecken("ggt", "test", 3, "umkehr", "umkehren",
    "In einer Dose liegen 36 Schokokekse, in einer zweiten mehr als 40 und weniger als 60 Butterkekse. Daraus entstehen möglichst viele gleiche Tüten mit je gleich vielen Keksen jeder Sorte, ohne Rest. Es sind genau 12 Tüten. Wie viele Butterkekse sind es? Wie viele Kekse jeder Sorte kommen in eine Tüte?",
    "Butterkekse: □, je Tüte Schokokekse: □, je Tüte Butterkekse: □", [48, 3, 4], ["12 · 4", "36 : 12", "48 : 12"],
    [(1, 12, "12", "die Zahl der Tüten als Zahl der Butterkekse genannt"), (1, 42, "36 + 6", "irgendeine Zahl über 40 gewählt, aber der ggT mit 36 ist nicht 12"),
     (2, 4, "48 : 12", "die Butterkekse je Tüte bei den Schokokekse eingetragen"), (3, 3, "36 : 12", "die Schokokekse je Tüte bei den Butterkeksen eingetragen"),
     (3, 7, "(36 + 48) : 12", "beide Sorten in einer Tüte zusammengezählt")],
    "Möglichst viele gleiche Tüten ohne Rest: Die Zahl der Tüten ist der ggT beider Zahlen, also 12. Die Butterkekse sind ein Vielfaches von 12 über 40 und unter 60: 48. Je Tüte: 36 : 12 = 3 Schokokekse und 48 : 12 = 4 Butterkekse."),
  "umkehr|zweite Zahl aus dem ggT")
I(B.luecken("ggt", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind sucht ggT(24, 40).\nZeile 1: Teiler von 24: 1, 2, 3, 4, 6, 12, 24.\nZeile 2: Teiler von 40: 1, 2, 4, 5, 8, 10, 20, 40.\nZeile 3: In beiden Listen stehen 1, 2 und 4.\nZeile 4: Also ist ggT(24, 40) = 4.\n" + ZF + "wie groß ist der ggT richtig?",
    "Fehler in Zeile □, ggT(24, 40) = □", [1, 8], ["1", "8"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie folgt nur aus der unvollständigen Liste"), (2, 4, "4", "mit der unvollständigen Liste weitergerechnet"), (2, 24, "24", "die größte Zahl aus nur einer Liste genommen")],
    "In Zeile 1 fehlt der Teiler 8 (24 = 3 · 8). Beide Listen enthalten 1, 2, 4 und 8. Der größte ist 8: ggT(24, 40) = 8."),
  "fehler|Teilerliste unvollständig")
I(B.auswahl("ggt", "korrektur", 2, "begruenden", None,
    "Ben sagt: „ggT(12, 30) = 60, denn 60 ist durch 12 und durch 30 teilbar.“ Was ist falsch?",
    ["Er hat ein Vielfaches gesucht, denn gesucht ist ein Teiler von 12 und 30.",
     "Er hat zu wenig gerechnet, denn der ggT ist immer das Produkt 12 · 30.",
     "Der ggT ist immer die kleinere der beiden Zahlen, denn er darf nicht größer sein, also 12.",
     "Nichts, denn der ggT ist die größte Zahl, die zu beiden Zahlen passt."],
    0, {1: "ggT mit dem Produkt verwechselt", 2: "geglaubt, der ggT sei die kleinere Zahl", 3: "die Zahl 60 für richtig gehalten"},
    "60 ist ein Vielfaches von 12 und 30, kein Teiler. Der ggT teilt beide Zahlen: Teiler von 12 sind 1, 2, 3, 4, 6, 12; von 30: 1, 2, 3, 5, 6, 10, 15, 30. ggT(12, 30) = 6."),
  "begruenden|Teiler und Vielfaches verwechselt")
I(B.luecken("ggt", "sicherung", 3, "transfer", "anwenden",
    "Aus 48 roten und 72 grünen Fliesen sollen möglichst viele gleiche Streifen gelegt werden. Jeder Streifen hat gleich viele rote und gleich viele grüne Fliesen, und es bleibt keine Fliese übrig. Wie viele Streifen sind es, und wie viele Fliesen jeder Farbe liegen in einem Streifen?",
    "Streifen: □, rote je Streifen: □, grüne je Streifen: □", [24, 2, 3], ["24", "48 : 24", "72 : 24"],
    [(1, 12, "12", "einen gemeinsamen Teiler genommen, aber nicht den größten"), (1, 48, "48", "die größte Zahl aus nur einer Liste genommen"),
     (2, 4, "48 : 12", "mit 12 Streifen gerechnet"), (3, 6, "72 : 12", "mit 12 Streifen gerechnet")],
    "Teiler von 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48. Teiler von 72: 1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72. Der größte gemeinsame Teiler ist 24. 24 Streifen, je 48 : 24 = 2 rote und 72 : 24 = 3 grüne Fliesen."),
  "transfer|Streifen aus zwei Farben")
I(B.zahl("ggt", "sicherung", 2, "transfer", "anwenden",
    "Zwei Bänder, 45 cm und 75 cm lang, sollen in lauter gleich lange Stücke geschnitten werden. Die Stücke sollen so lang wie möglich sein, und nichts bleibt übrig. Wie viele Stücke gibt es insgesamt?",
    8, "45 : 15 + 75 : 15",
    [(24, "120 : 5", "mit Stücken von nur 5 cm gerechnet"), (2, "2", "nur zwei Bänder gezählt"), (15, "15", "die Länge eines Stücks genannt")],
    "Teiler von 45: 1, 3, 5, 9, 15, 45. Teiler von 75: 1, 3, 5, 15, 25, 75. ggT = 15. Aus 45 cm werden 3 Stücke, aus 75 cm werden 5 Stücke: 8 Stücke."),
  "transfer|Bänder in Stücke schneiden")

# ---------------- kuerzen (VT8-026 bis 030) ----------------
I(B.luecken("kuerzen", "test", 3, "rueckwaerts", None,
    "Ein Bruch mit dem Nenner 96 wird vollständig gekürzt und ergibt 5/8. Mit welcher Zahl wurde gekürzt? Wie heißt der Zähler des ungekürzten Bruchs? Ein zweiter ungekürzter Bruch hat den Zähler 35 und ergibt gekürzt ebenfalls 5/8. Wie heißt sein Nenner?",
    "Gekürzt mit □, Zähler vorher: □, Nenner des zweiten Bruchs: □", [12, 60, 56], ["96 : 8", "5 · 12", "35 : 5 · 8"],
    [(1, 8, "8", "den gekürzten Nenner als Kürzungszahl genommen"), (2, 40, "5 · 8", "mit dem falschen Faktor 8 erweitert"), (2, 13, "5 + 8", "den Zähler und den Nenner addiert"),
     (3, 40, "35 + 5", "zum Nenner dieselbe Zahl addiert wie beim Zähler"), (3, 280, "35 · 8", "Zähler mit dem Nenner 8 malgenommen")],
    "Der Nenner wurde von 96 auf 8 gekürzt: 96 : 8 = 12. Also wurde mit 12 gekürzt, und der Zähler war 5 · 12 = 60. Beim zweiten Bruch: 35 : 5 = 7, also wurde mit 7 gekürzt und der Nenner ist 8 · 7 = 56."),
  "rueckwaerts|Kürzen rückgängig machen, zweimal")
I(B.luecken("kuerzen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind kürzt 48/72 vollständig.\nZeile 1: 48 und 72 sind beide durch 4 teilbar.\nZeile 2: 48 : 4 = 12 und 72 : 4 = 18.\nZeile 3: Also ist 48/72 = 12/18 vollständig gekürzt.\n" + ZF + "wie heißt der vollständig gekürzte Bruch?",
    "Fehler in Zeile □, vollständig gekürzt: □/□", [3, 2, 3], ["3", "48 : 24", "72 : 24"],
    [(1, 2, "2", "Zeile 2 gewählt, aber dort stimmt die Rechnung"), (2, 12, "12", "den Bruch nach dem ersten Kürzen genommen"), (3, 18, "72 : 4", "den Nenner nach dem ersten Kürzen genommen")],
    "12 und 18 sind noch durch 6 teilbar: 12/18 = 2/3. Direkt mit dem ggT 24: 48 : 24 = 2 und 72 : 24 = 3."),
  "fehler|nicht vollständig gekürzt")
I(B.auswahl("kuerzen", "korrektur", 2, "begruenden", None,
    "Ein Kind kürzt 12/20 so: 12 : 4 = 3 und 20 : 5 = 4, also 12/20 = 3/4. Was stimmt?",
    ["Falsch, denn man muss durch dieselbe Zahl teilen: richtig ist 3/5.",
     "Richtig, denn der Bruch ist jetzt einfacher geworden.",
     "Falsch, denn man muss immer durch 2 kürzen: richtig ist 6/10.",
     "Richtig, denn beide Zahlen wurden durch eine Zahl geteilt."],
    0, {1: "„einfacher“ mit „gleicher Wert“ verwechselt", 2: "gedacht, es muss immer durch 2 gekürzt werden und nur einmal", 3: "nicht gemerkt, dass zwei verschiedene Zahlen benutzt wurden"},
    "Beim Kürzen teilt man Zähler und Nenner durch dieselbe Zahl. 12 : 4 = 3 und 20 : 4 = 5, also 3/5. Aus 3/4 und 12/20 sieht man den Unterschied: 12/20 ist kleiner als 3/4."),
  "begruenden|zwei verschiedene Teiler")
I(B.luecken("kuerzen", "sicherung", 2, "darstellung", "zwei_wege",
    "Ina kürzt 60/90 in drei Schritten nacheinander (mit 2, dann 3, dann 5). Ben kürzt sofort mit dem ggT. Wie groß ist der ggT von 60 und 90, und welcher vollständig gekürzte Bruch kommt heraus?",
    "ggT: □, Bruch: □/□", [30, 2, 3], ["2 · 3 · 5", "60 : 30", "90 : 30"],
    [(1, 10, "10", "einen gemeinsamen Teiler genommen, aber nicht den größten"), (2, 6, "60 : 10", "nur mit 10 gekürzt (6/9)"), (3, 9, "90 : 10", "nur mit 10 gekürzt (6/9)")],
    "Die drei Kürzungsschritte zusammen sind 2 · 3 · 5 = 30. Das ist der ggT. 60 : 30 = 2 und 90 : 30 = 3, also 2/3."),
  "zwei_wege|in Schritten oder mit dem ggT kürzen")
tab(I(B.zahl("kuerzen", "sicherung", 2, "darstellung", None,
    "Die Tabelle zeigt, wie viele Kinder jeder Klasse mit dem Rad kommen. Bei wie vielen der vier Klassen ist der vollständig gekürzte Anteil 3/4?",
    2, "2",
    [(1, "1", "nur die erste passende Klasse gezählt"), (3, "3", "unvollständig gekürzte Anteile als passend gezählt")],
    "6a: 18/24 = 3/4. 6b: 20/30 = 2/3. 6c: 21/28 = 3/4. 6d: 24/40 = 3/5. Zwei Klassen haben 3/4."),
  "darstellung|Anteile aus einer Tabelle gekürzt vergleichen"), ["Klasse", "6a", "6b", "6c", "6d"], [["Rad", "18", "20", "21", "24"], ["Kinder", "24", "30", "28", "40"]])

# ---------------- verhaeltnis_kuerzen (VT8-031 bis 035) ----------------
I(B.luecken("verhaeltnis_kuerzen", "test", 3, "transfer", "anwenden",
    "Ein Seil ist 2 m lang. Es wird in zwei Stücke geschnitten, das erste Stück ist 60 cm lang. Wie verhalten sich die Längen erstes Stück : zweites Stück? Kürze so weit wie möglich. Ein zweites Seil wird im selben Verhältnis geschnitten, sein erstes Stück ist 90 cm lang. Wie lang ist sein zweites Stück?",
    "erstes : zweites = □ : □, zweites Stück beim zweiten Seil: □ cm", [3, 7, 210], ["60 : 20", "(200 - 60) : 20", "90 : 3 · 7"],
    [(1, 6, "60 : 10", "nur mit 10 gekürzt"), (2, 14, "(200 - 60) : 10", "nur mit 10 gekürzt"), (2, 20, "200 : 10", "die ganze Seillänge als zweites Stück genommen"),
     (3, 94, "90 + 4", "den Unterschied 4 addiert statt mit dem Faktor gerechnet"), (3, 270, "90 · 3", "mit dem ersten Verhältnisglied malgenommen")],
    "Das zweite Stück: 200 cm - 60 cm = 140 cm. Beide Längen in cm: 60 : 140. Durch 20 gekürzt: 3 : 7. Zweites Seil: Von 3 nach 90 gilt mal 30, also 7 · 30 = 210 cm."),
  "transfer|zweites Stück aus Gesamtlänge")
I(B.luecken("verhaeltnis_kuerzen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind soll 3 kg : 600 g kürzen.\nZeile 1: Es soll 3 kg : 600 g gekürzt werden.\nZeile 2: Ich teile beide Zahlen durch 3 und erhalte 1 : 200.\nZeile 3: Das Verhältnis ist 1 : 200.\n" + ZF + "wie lautet das gekürzte Verhältnis richtig?",
    "Fehler in Zeile □, richtig: □ : □", [2, 5, 1], ["2", "3000 : 600", "600 : 600"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie wiederholt nur den Fehler"), (2, 1, "3 : 3", "die Einheiten nicht angeglichen (1 : 200)"), (3, 200, "600 : 3", "die Einheiten nicht angeglichen (1 : 200)")],
    "Zeile 2 ist falsch: Erst gleiche Einheiten herstellen. 3 kg = 3 000 g. 3 000 : 600, durch 600 gekürzt: 5 : 1."),
  "fehler|Einheiten nicht angeglichen")
I(B.auswahl("verhaeltnis_kuerzen", "korrektur", 2, "begruenden", None,
    "In einem Korb liegen 15 Äpfel und 20 Birnen. Welche Aussage über das Verhältnis Äpfel : Birnen stimmt?",
    ["Auf 3 Äpfel kommen 4 Birnen, denn beide Zahlen wurden durch 5 geteilt.",
     "Auf 15 Äpfel kommen 5 Birnen, denn 20 - 15 = 5.",
     "Auf 1 Apfel kommt 1 Birne, denn beide Früchte sind Obst.",
     "Auf 4 Äpfel kommen 3 Birnen, denn die größere Zahl steht immer zuerst."],
    0, {1: "die Differenz statt des Verhältnisses genommen", 2: "gleich viele Früchte angenommen", 3: "die Reihenfolge Äpfel : Birnen vertauscht"},
    "15 : 20, beide Zahlen durch 5 geteilt: 3 : 4. Zuerst steht die Zahl der Äpfel."),
  "begruenden|Verhältnis aus zwei Anzahlen")
I(B.zahl("verhaeltnis_kuerzen", "sicherung", 2, "umkehr", "umkehren",
    "Ein Verhältnis wurde auf 2 : 3 gekürzt. Die erste Zahl war vorher 14. Wie groß war die zweite Zahl?",
    21, "14 : 2 · 3",
    [(16, "14 + 2", "zur ersten Zahl die Differenz addiert"), (17, "14 + 3", "3 addiert statt malgenommen"), (42, "14 · 3", "die erste Zahl mit 3 malgenommen")],
    "Von 2 auf 14 wurde mit 7 gekürzt: 14 : 2 = 7. Die zweite Zahl war 3 · 7 = 21. Probe: 14 : 21 durch 7 ist 2 : 3."),
  "umkehr|ursprüngliche Zahl aus dem gekürzten Verhältnis")
I(B.luecken("verhaeltnis_kuerzen", "sicherung", 3, "parameter", None,
    "In einer Dose liegen 12 blaue und 18 rote Murmeln. Dann kommen 6 rote Murmeln dazu. Wie lautet das Verhältnis blau : rot vorher, und wie nachher? Kürze beide Verhältnisse, so weit es geht.",
    "Vorher: □ : □, nachher: □ : □", [2, 3, 1, 2], ["12 : 6", "18 : 6", "12 : 12", "24 : 12"],
    [(1, 12, "12", "das Verhältnis nicht gekürzt"), (3, 2, "12 : 6", "nach dem Zuwachs unverändert gerechnet"), (4, 3, "18 : 6", "die 6 neuen Murmeln nicht dazugezählt")],
    "Vorher: 12 : 18, durch 6 gekürzt: 2 : 3. Nachher: 12 : 24, durch 12 gekürzt: 1 : 2."),
  "parameter|Zuwachs verändert das Verhältnis")

# ---------------- gleichwertig (VT8-036 bis 040) ----------------
I(B.luecken("gleichwertig", "test", 3, "transfer", "anwenden",
    "Beim Farbenmischen gilt Blau : Gelb = 4 : 7. Es werden 28 Eimer Gelb verwendet. Wie viele Eimer Blau gehören dazu, und wie viele Eimer Farbe sind es zusammen? Bei einer zweiten Mischung sind es 20 Eimer Blau. Wie viele Eimer Gelb gehören dazu?",
    "Blau: □ Eimer, zusammen: □ Eimer, zweite Mischung Gelb: □ Eimer", [16, 44, 35], ["28 : 7 · 4", "28 : 7 · 4 + 28", "20 : 4 · 7"],
    [(1, 25, "28 - 3", "den Unterschied 7 - 4 vom Gelb abgezogen"), (2, 28, "28", "nur das Gelb gezählt"), (2, 39, "28 + 11", "11 addiert statt mit dem Faktor gerechnet"),
     (3, 23, "20 + 3", "den Unterschied 3 addiert statt mit dem Faktor gerechnet"), (3, 80, "20 · 4", "mit dem Blau-Wert 4 statt dem Gelb-Wert 7 gerechnet")],
    "Von 7 nach 28 gilt mal 4. Blau: 4 · 4 = 16 Eimer. Zusammen 16 + 28 = 44 Eimer. Zweite Mischung: Von 4 nach 20 gilt mal 5, also Gelb 7 · 5 = 35 Eimer."),
  "transfer|Mischung hochrechnen, zwei Richtungen")
I(B.luecken("gleichwertig", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind soll 3 : 4 = □ : 20 ergänzen.\nZeile 1: Aus 4 wird 20, denn 4 · 5 = 20.\nZeile 2: Zur 3 addiere ich auch 5 und erhalte 3 + 5 = 8.\nZeile 3: Also ist 3 : 4 = 8 : 20.\n" + ZF + "wie heißt die fehlende Zahl richtig?",
    "Fehler in Zeile □, die fehlende Zahl ist □", [2, 15], ["2", "3 · 5"],
    [(1, 1, "1", "Zeile 1 gewählt, aber 4 · 5 = 20 stimmt"), (2, 8, "3 + 5", "5 addiert statt mit 5 malgenommen"), (2, 12, "3 · 4", "mit dem falschen Faktor 4 malgenommen")],
    "Von 4 nach 20 gilt mal 5 (4 · 5 = 20). Das muss auch für die 3 gelten, nicht plus 5. Also 3 · 5 = 15 und 3 : 4 = 15 : 20."),
  "fehler|addiert statt malgenommen")
I(B.auswahl("gleichwertig", "korrektur", 2, "begruenden", None,
    "Mischung A: 2 Becher Sirup auf 3 Becher Wasser. Mischung B: 6 Becher Sirup auf 8 Becher Wasser. Wie schmecken die Saftmischungen?",
    ["B schmeckt stärker nach Sirup, denn A entspricht 6 : 9, und B hat weniger Wasser.",
     "Beide schmecken gleich, denn bei beiden ist das Wasser nur etwas mehr als der Sirup.",
     "A schmeckt stärker nach Sirup, denn A hat die kleineren Zahlen.",
     "Beide schmecken gleich, denn von A nach B kommen zu beiden Zahlen 4 und 5 dazu."],
    0, {1: "nur grob geschätzt", 2: "kleinere Zahlen mit stärkerer Mischung verwechselt", 3: "zu den Zahlen addiert statt malgenommen"},
    "A mit 3 erweitert: 2 : 3 = 6 : 9. B hat 6 Sirup auf nur 8 Wasser, also mehr Sirup im Verhältnis. Die Mischungen sind nicht gleichwertig."),
  "begruenden|zwei Mischungen vergleichen")
I(B.luecken("gleichwertig", "sicherung", 2, "transfer", "anwenden",
    "Es gilt 4 : 9 = □ : 27 und ebenfalls 4 : 9 = 20 : □. Ergänze die fehlende Zahl im ersten und dann die im zweiten Verhältnis.",
    "Erstes Verhältnis: □, zweites Verhältnis: □", [12, 45], ["4 · 3", "9 · 5"],
    [(1, 22, "4 + 18", "18 addiert statt malgenommen"), (2, 25, "9 + 16", "16 addiert statt malgenommen"), (2, 36, "9 · 4", "mit dem Zähler 4 statt dem Faktor 5 malgenommen")],
    "Von 9 nach 27 gilt mal 3, also 4 · 3 = 12. Von 4 nach 20 gilt mal 5, also 9 · 5 = 45."),
  "transfer|zwei Lücken")
I(B.zahl("gleichwertig", "sicherung", 3, "parameter", None,
    "3 Kinder essen zusammen 2 Pizzen. Wie viele Kinder essen 8 Pizzen, wenn jedes Kind gleich viel isst?",
    12, "8 : 2 · 3",
    [(11, "8 + 3", "zu den Kindern addiert"), (16, "8 · 2", "Pizzen mit 2 malgenommen"), (4, "8 : 2", "nur den Faktor genannt")],
    "Von 2 Pizzen nach 8 Pizzen gilt mal 4. Kinder: 3 · 4 = 12. Also 3 : 2 = 12 : 8."),
  "parameter|mehr Pizzen, mehr Kinder")

# ---------------- gemischte_zahlen (VT8-041 bis 045) ----------------
I(B.luecken("gemischte_zahlen", "test", 3, "rueckwaerts", "bruecke",
    "Die gemischte Zahl 3 2/7 soll als Bruch mit dem Nenner 7 geschrieben werden. Dann soll man bestimmen, wie viele Siebtel noch bis zur 4 fehlen. Ein zweiter Bruch mit dem Nenner 7 liegt genau 3 Siebtel unter der 6. Welchen Zähler hat er?",
    "3 2/7 = □/7, bis zur 4 fehlen □ Siebtel, zweiter Bruch: □/7", [23, 5, 39], ["3 · 7 + 2", "4 · 7 - 23", "6 · 7 - 3"],
    [(1, 21, "3 · 7", "den Zähler 2 vergessen"), (1, 14, "3 · 2 + 8", "Ganze mal Zähler statt Ganze mal Nenner"), (2, 2, "2", "nur den Zähler des Rests genannt"),
     (3, 45, "6 · 7 + 3", "nach oben statt nach unten gezählt"), (3, 3, "3", "nur die 3 Siebtel genannt")],
    "3 Ganze sind 3 · 7 = 21 Siebtel, dazu 2: 23 Siebtel. Die 4 sind 4 · 7 = 28 Siebtel. 28 - 23 = 5 Siebtel fehlen. Die 6 sind 42 Siebtel, 3 Siebtel darunter sind 39 Siebtel."),
  "rueckwaerts|Abstand bis zur nächsten ganzen Zahl")
I(B.luecken("gemischte_zahlen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind wandelt 5 2/3 in einen unechten Bruch um.\nZeile 1: Jede ganze Zahl hat 3 Drittel.\nZeile 2: 5 Ganze sind 5 + 3 = 8 Drittel.\nZeile 3: Dazu kommen 2 Drittel: 8 + 2 = 10.\nZeile 4: Also ist 5 2/3 = 10/3.\n" + ZF + "wie heißt der Zähler des unechten Bruchs richtig?",
    "Fehler in Zeile □, der richtige Zähler ist □", [2, 17], ["2", "5 · 3 + 2"],
    [(1, 3, "3", "Zeile 3 gewählt, aber sie rechnet nur mit dem Fehler weiter"), (2, 10, "5 + 3 + 2", "Ganze und Nenner addiert"), (2, 13, "5 · 2 + 3", "Ganze mal Zähler statt Ganze mal Nenner")],
    "Zeile 2 ist falsch: 5 Ganze sind 5 · 3 = 15 Drittel, nicht 5 + 3. Dazu 2 Drittel: 17 Drittel. Also 5 2/3 = 17/3."),
  "fehler|Ganze plus Nenner statt mal")
I(B.auswahl("gemischte_zahlen", "korrektur", 2, "begruenden", None,
    "Mia wandelt 14/5 um: 14 : 5 = 2 Rest 4. Sie schreibt 2 5/4. Was ist falsch?",
    ["Der Rest gehört in den Zähler, denn der Nenner 5 bleibt: richtig ist 2 4/5.",
     "Der Rest muss mit den Ganzen malgenommen werden, denn 2 · 4 = 8: richtig ist 8/5.",
     "Nichts, denn der Rest steht immer unter dem Bruchstrich.",
     "Die Ganzen müssen 3 sein, denn man rundet immer auf."],
    0, {1: "Ganze mal Rest gerechnet", 2: "Rest und Nenner vertauscht, trotzdem für richtig gehalten", 3: "aufgerundet statt mit Rest geteilt"},
    "14 : 5 = 2 Rest 4: 2 ganze Fünfer-Gruppen, 4 Fünftel bleiben. 2 4/5. Probe: 2 · 5 + 4 = 14."),
  "begruenden|Rest an der falschen Stelle")
I(B.luecken("gemischte_zahlen", "sicherung", 2, "darstellung", "bruecke",
    "Der unechte Bruch 47/9 liegt zwischen zwei benachbarten ganzen Zahlen (die zweite ist um 1 größer als die erste). Welche sind das, zuerst die kleinere? Wie lautet die gemischte Zahl?",
    "Benachbarte ganze Zahlen: □ und □, gemischte Zahl: □ □/9", [5, 6, 5, 2], ["5", "5 + 1", "5", "47 - 5 · 9"],
    [(1, 4, "36 : 9", "den Rest falsch bestimmt, 4 Ganze"), (3, 6, "5 + 1", "nach oben gerundet"), (4, 47, "47", "den Zähler als Rest genommen")],
    "47 : 9 = 5 Rest 2. Es sind 5 Ganze und 2 Neuntel: 5 2/9. Sie liegt zwischen 5 und 6."),
  "darstellung|zwischen welchen ganzen Zahlen")
I(B.zahl("gemischte_zahlen", "sicherung", 2, "transfer", "anwenden",
    "Ein Kind hat 5 1/3 Liter Saft. Es füllt Becher, in die je 1/3 Liter passt. Wie viele Becher kann es füllen?",
    16, "5 · 3 + 1",
    [(15, "5 · 3", "den Rest 1/3 vergessen"), (6, "5 + 1", "Ganze und Zähler addiert"), (8, "5 + 3", "Ganze und Nenner addiert")],
    "Jeder Liter hat 3 Drittel: 5 Liter sind 15 Drittel. Dazu 1 Drittel: 16 Drittel, also 16 Becher."),
  "transfer|wie oft passt 1/3 hinein")

# ---------------- kgv (VT8-046 bis 050) ----------------
I(B.luecken("kgv", "test", 3, "umkehr", "umkehren",
    "Zwei Läufer starten gleichzeitig am Start. Läufer A braucht für eine Runde 12 Minuten, Läufer B eine ganze Zahl von Minuten, mehr als 12 und weniger als 20. Zum ersten Mal wieder gleichzeitig am Start sind sie nach genau 60 Minuten. Wie viele Minuten braucht B für eine Runde? Wie viele Runden sind dann A und B gelaufen?",
    "B braucht □ Minuten je Runde, A läuft □ Runden, B läuft □ Runden", [15, 5, 4], ["60 : 4", "60 : 12", "60 : 15"],
    [(1, 20, "60 : 3", "ein Teiler von 60 gewählt, der nicht im Bereich liegt"), (1, 12, "60 : 5", "die Rundenzeit von A genommen"),
     (2, 4, "60 : 15", "die Rundenzahlen von A und B vertauscht"), (3, 5, "60 : 12", "die Rundenzahlen von A und B vertauscht"),
     (3, 48, "60 - 12", "Minuten statt Runden genannt")],
    "Nach 60 Minuten ist B ganzzahlig oft gelaufen, also ist seine Rundenzeit ein Teiler von 60 zwischen 12 und 20: 15 Minuten. A läuft 60 : 12 = 5 Runden, B läuft 60 : 15 = 4 Runden. Probe: 60 ist das erste gemeinsame Vielfache von 12 und 15 (Vielfache von 15: 15, 30, 45, 60)."),
  "umkehr|Rundenzeit aus dem gemeinsamen Start")
I(B.luecken("kgv", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind sucht kgV(9, 6).\nZeile 1: Vielfache von 9: 9, 18, 27, 36.\nZeile 2: Vielfache von 6: 6, 12, 18, 24, 30, 36.\nZeile 3: In beiden Reihen steht 36 als erste gemeinsame Zahl.\nZeile 4: Also ist kgV(9, 6) = 36.\n" + ZF + "wie groß ist das kgV richtig?",
    "Fehler in Zeile □, kgV(9, 6) = □", [3, 18], ["3", "18"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie wiederholt nur den Fehler"), (2, 36, "36", "die zweite gemeinsame Zahl genommen"), (2, 54, "9 · 6", "das Produkt genommen")],
    "In beiden Reihen steht schon 18. Das ist das erste gemeinsame Vielfache: kgV(9, 6) = 18, nicht 36."),
  "fehler|erste gemeinsame Zahl übersehen")
I(B.auswahl("kgv", "korrektur", 2, "begruenden", None,
    "Tom sagt: „Das kgV von 5 und 10 ist 50, denn 5 · 10 = 50.“ Was stimmt?",
    ["Falsch, denn 10 steht schon in der Fünferreihe und ist das kgV.",
     "Richtig, denn das kgV ist immer das Produkt beider Zahlen.",
     "Falsch, denn das kgV muss kleiner als beide Zahlen sein, also kleiner als 5.",
     "Richtig, denn 50 steht in der Fünfer- und in der Zehnerreihe."],
    0, {1: "kgV immer als Produkt gerechnet", 2: "Vielfache mit Teilern verwechselt", 3: "ein gemeinsames Vielfaches mit dem kleinsten verwechselt"},
    "Fünferreihe: 5, 10, 15. Zehnerreihe: 10, 20. Das erste gemeinsame Vielfache ist 10. 50 ist zwar auch gemeinsames Vielfaches, aber nicht das kleinste."),
  "begruenden|Produkt ist nicht immer das kgV")
I(B.zahl("kgv", "sicherung", 3, "umkehr", "umkehren",
    "Das kgV von 8 und einer zweiten Zahl ist 40. Die zweite Zahl ist kleiner als 8. Wie heißt sie?",
    5, "40 : 8",
    [(40, "40", "das kgV als zweite Zahl genommen"), (10, "40 : 4", "eine Zahl größer als 8 genannt"), (4, "8 : 2", "einen Teiler von 8 genannt")],
    "Die Zahl muss 40 teilen und darf nicht größer als 8 sein: 1, 2, 4, 5. Nur bei 5 ist das kgV mit 8 genau 40 (Vielfache von 8: 8, 16, 24, 32, 40). Bei 4 wäre es 8."),
  "umkehr|zweite Zahl aus dem kgV")
I(B.zahl("kgv", "sicherung", 2, "transfer", None,
    "An einer Kette mit 84 Perlen ist jede 4. Perle rot und jede 6. Perle blau. Perlen, die beides sein sollen, bekommen einen goldenen Punkt. Wie viele Perlen haben einen goldenen Punkt?",
    7, "84 : 12",
    [(21, "84 : 4", "nur die roten Perlen gezählt"), (14, "84 : 6", "nur die blauen Perlen gezählt"), (35, "21 + 14", "rote und blaue Perlen zusammengezählt")],
    "Rot und blau zugleich: Vielfache von 4 und 6, das kgV ist 12. Jede 12. Perle hat einen Punkt: 84 : 12 = 7 Perlen."),
  "transfer|Perlenmuster")

# ---------------- vergleichen (VT8-051 bis 055) ----------------
I(B.luecken("vergleichen", "test", 3, "transfer", "anwenden",
    "Drei gleich große Kuchen: Von Tims Kuchen ist 5/6 gegessen, von Evas 7/9 und von Pauls 11/12. Auf welchen Hauptnenner kann man alle drei bringen? Welchen Zähler hat der größte der drei Brüche dann?",
    "Hauptnenner: □, Zähler des größten Bruchs: □", [36, 33], ["36", "11 · 3"],
    [(1, 72, "6 · 12", "das Produkt statt des Hauptnenners genommen"), (1, 18, "18", "nur den Hauptnenner von 6 und 9 genommen"), (2, 11, "11", "den Zähler vor dem Erweitern genommen")],
    "Vielfache von 12: 12, 24, 36. 36 steht auch in der Sechser- und Neunerreihe. 5/6 = 30/36, 7/9 = 28/36, 11/12 = 33/36. Der größte Bruch hat den Zähler 33."),
  "transfer|drei Brüche, ein Hauptnenner")
I(B.luecken("vergleichen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind vergleicht 3/4 und 4/5.\nZeile 1: Der Hauptnenner von 4 und 5 ist 20.\nZeile 2: 3/4 = 15/20 und 4/5 = 16/20.\nZeile 3: 15 ist kleiner als 16.\nZeile 4: Also ist 3/4 größer als 4/5.\n" + ZF + "welcher der beiden Brüche hat den Nenner, der zum größeren Bruch gehört?",
    "Fehler in Zeile □, der größere Bruch hat den Nenner □", [4, 5], ["4", "5"],
    [(1, 3, "3", "Zeile 3 gewählt, aber 15 < 16 stimmt"), (2, 4, "4", "den Nenner des kleineren Bruchs genannt"), (2, 20, "20", "den Hauptnenner genannt")],
    "Zeile 4 ist falsch: Weil 15 < 16, ist 3/4 kleiner als 4/5. Der größere Bruch ist 4/5, Nenner 5."),
  "fehler|falscher Schluss aus dem Zählervergleich")
I(B.auswahl("vergleichen", "korrektur", 2, "begruenden", None,
    "Paul sagt: „5/8 ist größer als 3/4, weil 5 + 8 = 13 größer ist als 3 + 4 = 7.“ Was stimmt?",
    ["Falsch, denn 3/4 = 6/8, und 6 Achtel sind mehr als 5 Achtel.",
     "Richtig, denn die Zahlen von 5/8 sind zusammen größer.",
     "Richtig, denn Achtel sind größere Stücke als Viertel.",
     "Falsch, denn 5 ist kleiner als 6, also ist der Bruch immer kleiner."],
    0, {1: "Zähler und Nenner zusammengezählt", 2: "Stücke mit größerem Nenner für größer gehalten", 3: "Zähler verschiedener Nenner direkt verglichen"},
    "Hauptnenner 8: 3/4 = 6/8. 5/8 < 6/8, also ist 5/8 kleiner als 3/4."),
  "begruenden|Summe von Zähler und Nenner ist kein Maß")
I(B.luecken("vergleichen", "sicherung", 2, "darstellung", "zwei_wege",
    "Mia sucht den Hauptnenner von 11/18 und 7/24 mit der Primfaktorzerlegung. Wie heißt der Hauptnenner? Welchen Zähler hat der größere der beiden Brüche, wenn beide diesen Nenner haben?",
    "Hauptnenner: □, größerer Zähler: □", [72, 44], ["2 · 2 · 2 · 3 · 3", "11 · 4"],
    [(1, 432, "18 · 24", "das Produkt der Nenner genommen"), (1, 36, "2 · 2 · 3 · 3", "den Faktor 2 zu selten genommen (kleinstes Vielfaches von 18 nur)"), (2, 21, "7 · 3", "den kleineren Zähler genannt")],
    "18 = 2 · 3 · 3 und 24 = 2 · 2 · 2 · 3. Jeder Faktor so oft wie nötig: 2 · 2 · 2 · 3 · 3 = 72. 11/18 = 44/72, 7/24 = 21/72. Der größere Bruch hat den Zähler 44."),
  "zwei_wege|Hauptnenner über Primfaktoren")
I(B.auswahl("vergleichen", "sicherung", 3, "transfer", None,
    "Von zwei gleich großen Kuchen ist beim Apfelkuchen noch 5/6, beim Schokokuchen noch 7/9 übrig. Was stimmt?",
    ["Vom Apfelkuchen ist mehr übrig, denn 5/6 = 15/18 und 7/9 = 14/18.",
     "Vom Schokokuchen ist mehr übrig, denn Neuntel sind kleinere Stücke als Sechstel.",
     "Beide gleich viel, denn bei beiden fehlt ein einziges Stück.",
     "Vom Schokokuchen ist mehr übrig, denn der Zähler 7 ist größer als 5."],
    0, {1: "die Stückgröße mit der Menge gleichgesetzt", 2: "die Stückzahl des Fehlenden nicht beachtet", 3: "Zähler verschiedener Nenner direkt verglichen"},
    "Hauptnenner 18: 5/6 = 15/18, 7/9 = 14/18. 15 > 14, also ist vom Apfelkuchen mehr übrig."),
  "transfer|Kuchenreste")

# ---------------- zahlenstrahl (VT8-056 bis 060) ----------------
I(B.luecken("zahlenstrahl", "test", 3, "umkehr", "umkehren",
    "Ein Zahlenstrahl geht von 0 bis 3. Jede Einheit ist in 6 gleiche Stücke geteilt. Der Punkt P liegt bei 2 1/3. Wie viele Schritte (jeder Schritt ist ein Stück) liegt P rechts von der 0? Q liegt 3 Schritte weiter rechts als P. Welchen Zähler hat Q als Bruch mit dem Nenner 6?",
    "P liegt □ Schritte rechts von 0, Q = □/6", [14, 17], ["2 · 6 + 2", "14 + 3"],
    [(1, 7, "2 · 3 + 1", "mit dem Nenner 3 statt 6 gerechnet"), (1, 13, "2 · 6 + 1", "den Zähler 1 ohne Erweitern addiert"),
     (2, 10, "7 + 3", "mit den 7 Schritten von P gerechnet"), (2, 16, "13 + 3", "mit den 13 Schritten von P gerechnet")],
    "2 1/3 = 2 2/6 (mit 2 erweitert). 2 Ganze sind 12 Sechstel, dazu 2: P liegt 14 Schritte rechts von 0. Q liegt 3 Schritte weiter, bei 17 Schritten: Q = 17/6."),
  "umkehr|Strich und Bruch verbinden")
I(B.luecken("zahlenstrahl", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Zahlenstrahl geht von 0 bis 2 und ist in 10 gleiche Stücke geteilt. Ein Punkt liegt 7 Schritte rechts von der 0 (jeder Schritt ist ein Stück).\nZeile 1: Bei einem Schritt nach rechts wird die Zahl um 1/10 größer.\nZeile 2: Nach 7 Schritten ist die Zahl 7/10.\nZeile 3: Der Punkt ist 7/10.\n" + ZF + "welcher Bruch ist der Punkt richtig (Nenner 5)?",
    "Fehler in Zeile □, der Punkt ist □/□", [1, 7, 5], ["1", "7", "5"],
    [(1, 2, "2", "Zeile 2 gewählt, aber sie zählt nur auf dem falschen Stück weiter"), (2, 10, "10", "den Nenner nicht angepasst"), (3, 10, "2 · 5", "den Nenner nicht gekürzt")],
    "Der Strahl geht bis 2 und hat 10 gleiche Stücke, also wird die Zahl bei einem Schritt um 2/10 = 1/5 größer. 7 Schritte sind 7/5. Das ist größer als 1, passend zu 7 von 10 Schritten."),
  "fehler|Strahlende bei 2 übersehen")
I(B.auswahl("zahlenstrahl", "korrektur", 2, "begruenden", None,
    "Ein Zahlenstrahl reicht von 0 bis 2 und ist in Viertel geteilt. Ina sagt: „7/4 liegt zwischen 0 und 1, denn ein Bruch ist immer kleiner als 1.“ Was stimmt?",
    ["Falsch, denn 4 Viertel sind schon 1, und 7/4 liegt weiter rechts.",
     "Richtig, denn ein Bruch ist immer kleiner als 1.",
     "Falsch, denn 7/4 liegt genau bei der 2, denn 7 ist fast 8.",
     "Richtig, denn man zählt 7 Schritte von der 2 nach links."],
    0, {1: "gemeint, jeder Bruch liege vor der 1", 2: "7/4 mit 8/4 = 2 gleichgesetzt", 3: "von der falschen Seite gezählt"},
    "Vom 0 an liegen 4 Viertel bei der 1. Mit 7 Vierteln geht man noch 3 Viertel über die 1 hinaus, also zwischen 1 und 2. 8 Viertel wären die 2."),
  "begruenden|Brüche über 1")
I(B.luecken("zahlenstrahl", "sicherung", 3, "transfer", "anwenden",
    "Ein Zahlenstrahl geht von 0 bis 3. Jede Einheit ist in 6 gleiche Stücke geteilt. Der Punkt P liegt 14 Schritte rechts von der 0 (jeder Schritt ist ein Stück). Schreibe P als gemischte Zahl, den Bruchteil so einfach wie möglich (Zähler und Nenner durch dieselbe Zahl geteilt, bis es nicht mehr geht).",
    "P = □ □/□", [2, 1, 3], ["(14 - 2) : 6", "2 : 2", "6 : 2"],
    [(1, 14, "14", "die Schritte als Ganze genommen"), (2, 2, "2", "den Bruchteil nicht gekürzt (2/6)"), (3, 6, "6", "den Bruchteil nicht gekürzt (2/6)")],
    "14 Sechstel sind 2 Ganze (12 Sechstel) und 2 Sechstel. 2/6 gekürzt durch 2 ist 1/3. P = 2 1/3."),
  "transfer|Strich zählen, umwandeln und kürzen")
I(B.zahl("zahlenstrahl", "sicherung", 2, "transfer", "anwenden",
    "Ein Weg ist 3 km lang. Alle 1/5 km steht ein Schild, das erste bei 1/5 km. Die Hütte liegt bei 8/5 km, das Ziel bei 3 km. Wie lang ist das Wegstück von der Hütte bis zum Ziel? Gib die Länge in Fünftelkilometern an (nicht die Zahl der Schilder).",
    7, "15 - 8",
    [(15, "15", "alle Fünftelkilometer des Weges genannt"), (3, "3", "die Kilometer des Weges genannt"), (8, "8", "die Fünftelkilometer bis zur Hütte genannt")],
    "Das Ziel 3 km = 15/5 km. Die Hütte liegt bei 8/5 km. Von 8/5 bis 15/5 sind es 7 Fünftelkilometer."),
  "transfer|Schilder am Weg")

# ---------------- zahlbereiche (VT8-061 bis 065) ----------------
I(B.luecken("zahlbereiche", "test", 3, "transfer", "anwenden",
    "Vier Thermometer zeigen -3/4 °C, -1/2 °C, -5/8 °C und 1/4 °C. Welche Temperatur ist am kältesten? Wie viele der vier Temperaturen sind kälter als -1/2 °C?",
    "Am kältesten: -□/□ °C, kälter als -1/2 °C: □", [3, 4, 2], ["3", "4", "2"],
    [(1, 1, "1", "die kleinste Zahl im Zähler als kältesten Wert genommen"), (2, 2, "2", "den Nenner des Bruchs -1/2 genommen"), (3, 1, "1", "nur -3/4 gezählt, -5/8 vergessen"), (3, 3, "3", "-1/2 und 1/4 mitgezählt")],
    "Alle mit Nenner 8: -3/4 = -6/8, -1/2 = -4/8, -5/8, 1/4 = 2/8. Weiter links ist kälter: -6/8 ist am kältesten, also -3/4. Kälter als -4/8 sind -6/8 und -5/8: zwei Temperaturen."),
  "transfer|negative Brüche ordnen")
I(B.luecken("zahlbereiche", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind ordnet -2/3 und -3/4.\nZeile 1: 2/3 = 8/12 und 3/4 = 9/12.\nZeile 2: 8 ist kleiner als 9, also ist 2/3 kleiner als 3/4.\nZeile 3: Also gilt auch -2/3 < -3/4.\nZeile 4: Am Zahlenstrahl liegt -2/3 links von -3/4.\n" + ZF + "welcher Bruch ist kleiner? Gib ihn ohne Minus an.",
    "Fehler in Zeile □, kleiner ist -□/□", [3, 3, 4], ["3", "3", "4"],
    [(1, 2, "2", "Zeile 2 gewählt, aber sie rechnet bei den positiven Brüchen richtig"), (2, 2, "2", "den Zähler des größeren Bruchs -2/3 genannt"), (3, 3, "3", "den Nenner des größeren Bruchs genannt")],
    "Bei negativen Zahlen ist die mit dem größeren Betrag weiter links, also kleiner. -3/4 = -9/12 liegt links von -2/3 = -8/12. Zeile 3 ist falsch."),
  "fehler|Ordnung bei negativen Brüchen umgekehrt")
I(B.auswahl("zahlbereiche", "korrektur", 2, "begruenden", None,
    "Lena sagt: „5/8 bedeutet 8 : 5, denn der Bruchstrich heißt geteilt, und die größere Zahl steht vorne.“ Wie ist es richtig?",
    ["Der Bruchstrich bedeutet 5 : 8, denn der Zähler wird geteilt: 5 Pizzen auf 8 Kinder.",
     "Es stimmt so, denn die größere Zahl muss immer zuerst gerechnet werden, also 8 : 5.",
     "Der Bruchstrich bedeutet 5 - 8, denn Brüche sind Differenzen.",
     "Der Bruchstrich bedeutet 5 · 8, denn man nimmt beide Zahlen mal."],
    0, {1: "die Reihenfolge nach der Größe der Zahlen gewählt", 2: "den Bruchstrich als Minus gelesen", 3: "den Bruchstrich als Malzeichen gelesen"},
    "Jeder Bruch ist ein Quotient: a/b = a : b. 5/8 ist 5 : 8, also 5 Pizzen für 8 Kinder."),
  "begruenden|Bruch als Quotient richtig lesen")
I(B.zahl("zahlbereiche", "sicherung", 3, "umkehr", "umkehren",
    "Auf dem Zahlenstrahl liegt der Bruch -□/8 rechts von -1/2 und links von -1/4. Er ist also größer als -1/2 und kleiner als -1/4. Welche Zahl gehört in das Kästchen?",
    3, "3",
    [(4, "4", "-1/2 als -4/8 selbst als Antwort genannt"), (2, "2", "-1/4 als -2/8 selbst als Antwort genannt"), (5, "5", "den Strahl nach der falschen Seite geordnet")],
    "-1/2 = -4/8 und -1/4 = -2/8. Dazwischen liegt -3/8 (weiter links ist kleiner: -4/8 < -3/8 < -2/8)."),
  "umkehr|Zähler zwischen zwei negativen Brüchen")
I(B.luecken("zahlbereiche", "sicherung", 2, "transfer", "anwenden",
    "4 Kinder teilen 3 Tafeln Schokolade gerecht. Welcher Bruch einer Tafel ist das für ein Kind? Wie viele Tafeln bekommen 8 Kinder zusammen, wenn jedes Kind so viel wie dieses bekommt?",
    "Ein Kind: □/□ Tafel, 8 Kinder: □ Tafeln", [3, 4, 6], ["3", "4", "8 : 4 · 3"],
    [(1, 4, "4", "Zähler und Nenner vertauscht"), (2, 3, "3", "Zähler und Nenner vertauscht"), (3, 8, "8", "die Zahl der Kinder genannt"), (3, 24, "8 · 3", "ohne durch 4 zu teilen")],
    "Der Bruch ist 3 : 4 = 3/4. Für 8 Kinder: 3/4 von 8 sind 8 : 4 · 3 = 6 Tafeln."),
  "transfer|Teilen gerecht")

# ---------------- verstehen (VT8-066 bis 070) ----------------
I(B.luecken("verstehen", "test", 3, "begruenden", "bruecke",
    "Behauptung: „Zwischen 1/3 und 1/2 liegt kein Bruch mit dem Nenner 12.“ Ein Gegenbeispiel hat den Nenner 12 und ist größer als 1/3 und kleiner als 1/2 (es gibt genau eines). Wie heißt sein Zähler? Wie viele Brüche mit dem Nenner 24 erfüllen dasselbe (auch kürzbare zählen mit)?",
    "Zähler des Gegenbeispiels: □, Brüche mit Nenner 24: □", [5, 3], ["5", "3"],
    [(1, 4, "4", "1/3 = 4/12 selbst als Gegenbeispiel genommen"), (1, 6, "6", "1/2 = 6/12 selbst als Gegenbeispiel genommen"), (2, 5, "12 - 8 + 1", "die Grenzen 8/24 und 12/24 mitgezählt"), (2, 4, "12 - 8", "nur eine Grenze ausgeschlossen")],
    "1/3 = 4/12 und 1/2 = 6/12. Dazwischen liegt 5/12, das ist das Gegenbeispiel. Mit Nenner 24: 1/3 = 8/24 und 1/2 = 12/24, dazwischen 9/24, 10/24 und 11/24: drei Brüche."),
  "bruecke|Gegenbeispiel durch gemeinsamen Nenner")
I(B.luecken("verstehen", "korrektur", 2, "fehler", "fehler_detektiv",
    "Ein Kind prüft die Aussage „Erweitern macht einen Bruch größer“.\nZeile 1: Ich teste 1/2 und erweitere mit 2: 2/4.\nZeile 2: Ich vergleiche 2/4 mit 1/2.\nZeile 3: 2 ist größer als 1, also ist 2/4 größer als 1/2.\nZeile 4: Die Aussage stimmt.\n" + ZF + "wie viele Viertel sind 1/2?",
    "Fehler in Zeile □, 1/2 = □/4", [3, 2], ["3", "2"],
    [(1, 4, "4", "Zeile 4 gewählt, aber sie folgt nur aus dem Fehler"), (2, 1, "1", "den Zähler vor dem Erweitern genannt"), (2, 4, "4", "den Nenner als Zähler genannt")],
    "Zeile 3 ist falsch: Zähler mit verschiedenen Nennern darf man nicht vergleichen. 1/2 = 2/4, beide sind gleich. Erweitern ändert den Wert nicht, die Aussage ist falsch."),
  "fehler|Zähler allein verglichen")
I(B.auswahl("verstehen", "korrektur", 2, "begruenden", None,
    "Ben prüft die Aussage „Ein Bruch mit größerem Nenner ist kleiner.“ an 1/2, 1/3 und 1/4. Er sagt: „Alle drei Beispiele passen, also stimmt sie immer.“ Was ist falsch?",
    ["Drei Beispiele beweisen nichts, denn 3/4 gegen 1/2 widerlegt die Aussage.",
     "Er hätte zehn Beispiele testen müssen, denn dann wäre die Aussage bewiesen.",
     "Nichts, denn wenn mehrere Beispiele passen, stimmt eine Aussage immer.",
     "Er hat falsch gerechnet, denn 1/3 ist größer als 1/2."],
    0, {1: "mit mehr Beispielen sei die Aussage bewiesen", 2: "viele passende Beispiele als Beweis genommen", 3: "1/3 und 1/2 verwechselt"},
    "Ein einziges Gegenbeispiel genügt: 3/4 hat den größeren Nenner als 1/2, ist aber größer (3/4 = 3/4, 1/2 = 2/4)."),
  "begruenden|passende Beispiele beweisen nichts")
I(B.auswahl("verstehen", "sicherung", 2, "begruenden", None,
    "Die Aussage lautet: „Addiert man zu Zähler und Nenner 2, bleibt der Bruch gleich.“ Jan testet 1/1 zu 3/3 und sagt: „Stimmt!“ Anna testet 1/2 zu 3/4. Wer kann damit die Aussage widerlegen?",
    ["Nur Anna, denn 3/4 ist größer als 1/2, aber bei Jan ist 3/3 = 1.",
     "Nur Jan, denn 3/3 ist ein anderer Bruch als 1/1.",
     "Beide, denn bei beiden ändern sich Zähler und Nenner.",
     "Keiner, denn zwei Beispiele reichen nicht."],
    0, {1: "3/3 und 1/1 nicht als gleich erkannt", 2: "Änderung der Zahlen mit Änderung des Werts verwechselt", 3: "geglaubt, man brauche viele Beispiele zum Widerlegen"},
    "1/1 = 1 und 3/3 = 1: gleich, passt zur Aussage. 1/2 = 2/4 und 3/4 ist größer: Gegenbeispiel."),
  "gegenmeinung|welches Beispiel widerlegt")
I(B.luecken("verstehen", "sicherung", 3, "parameter", "anwenden",
    "Eine Aussage lautet: „Verdoppelt man den Nenner eines Bruchs, wird der Bruch doppelt so groß.“ Ein Kind testet 3/5. Wie heißt der Bruch mit verdoppeltem Nenner? Um wie viele Zehntel ist er kleiner als 3/5?",
    "Mit verdoppeltem Nenner: □/□, kleiner um □ Zehntel", [3, 10, 3], ["3", "5 · 2", "6 - 3"],
    [(1, 6, "3 · 2", "den Zähler verdoppelt"), (2, 5, "5", "den Nenner nicht verdoppelt"), (3, 6, "6", "3/5 = 6/10 als Unterschied genannt")],
    "3/5 mit verdoppeltem Nenner ist 3/10. 3/5 = 6/10. 6/10 - 3/10 = 3/10, also um 3 Zehntel kleiner. Der Bruch ist halb so groß: Die Aussage ist widerlegt."),
  "parameter|Nenner verdoppeln")
