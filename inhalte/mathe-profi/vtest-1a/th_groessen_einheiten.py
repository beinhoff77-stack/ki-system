T = "groessen.einheiten"
GR = "id.verhaeltnisse.groesse"
SW = "rr.stellenwert"
LP = "M5 4"
# Welle 3 (01.12.), Klasse 5: Verstehens-Aufgaben zu groessen.einheiten, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle3-groessen.einheiten.md): laenge, zeit, kommaschreibweise, massstab (Muster RVRVVRVR).
# ═════════ laenge ═════════
neu(T, "laenge", "test", "transfer", Z(
    "Lisa geht 2 km zur Schule. Jeder ihrer Schritte ist genau 50 cm lang. Wie viele Schritte macht sie auf dem Schulweg?",
    4000, "2 * 1000 * 100 // 50", lambda: (2 * 1000 * 100) // 50,
    "Erst in dieselbe Einheit bringen. In die kleinere Einheit nimmst du mal: 2 km = 2 · 1 000 m = 2 000 m, und 2 000 m = 2 000 · 100 cm = 200 000 cm. "
    "Dann teilen: 200 000 cm : 50 cm = 4 000 Schritte. Probe: 2 Schritte sind 1 m, 2 000 m sind 4 000 Schritte.",
    [(40, "Nur bis Meter umgerechnet und dann durch 50 geteilt: 2 · 1 000 : 50", "2 * 1000 // 50"),
     (400, "Mit zehntausend Zentimetern je Kilometer gerechnet: (2 · 10 000) : 50", "2 * 10000 // 50")], einheit="Schritte"),
    regel=GR, lehrplan=LP, idee="zwei_stufen_umrechnen", bauplan="h", schema=False, alt=None,
    bestand="themen laenge (Test) „Rechne um: 13 km = ? m“; rollend-2 „Von einem 1,2 m langen Band werden Stücke von je 15 cm abgeschnitten …“",
    unterschied="Dort eine Umrechnung oder kleine Zahlen; hier zwei Umrechnungsstufen (km → m → cm) und danach eine Teilung, eingekleidet. Warum kein Schema: Kein Bestandsformat; man muss selbst die gemeinsame Einheit wählen.")
neu(T, "laenge", "korrektur", "umkehr", Z(
    "Ein Kind schreibt: 6 m = 60 cm. Um wie viele Zentimeter ist seine Zahl zu klein?",
    540, "6 * 100 - 60", lambda: 6 * 100 - 60,
    "Von m bis cm sind es zwei Spalten in der Einheitentafel: m, dm, cm. Also 1 m = 100 cm und 6 m = 600 cm. "
    "Das Kind ist nur eine Spalte weit gekommen, 60 sind Dezimeter. 600 − 60 = 540 Zentimeter fehlen.",
    [(600, "Die richtige Länge genannt statt des Unterschieds: 6 · 100", "6 * 100"),
     (54, "Den Unterschied in Dezimetern statt in Zentimetern angegeben: (600 − 60) : 10", "(6 * 100 - 60) // 10")], einheit="cm"),
    regel=GR, lehrplan=LP, idee="eine_spalte_zu_wenig", bauplan="b", schema=False, alt=None,
    bestand="themen laenge (Fehlerbild) „7 m = 70 cm ist falsch: Das ist erst eine Spalte weiter, bei dm“",
    unterschied="Dort wird der Fehler erklärt; hier soll seine Größe bestimmt werden, und ein Fehlbild ist wieder eine Spalte daneben (dm). Warum kein Schema: Gefragt ist der Unterschied, nicht die Umrechnung.")
neu(T, "laenge", "korrektur", "darstellung", Z(
    "In der Einheitentafel mit den Spalten m, dm und cm steht eine Länge: in der Spalte m die Ziffer 4, in der Spalte dm die Ziffer 0, in der Spalte cm die Ziffer 6. Wie viele Zentimeter sind das?",
    406, "4 * 100 + 0 * 10 + 6", lambda: int("406"),
    "In jede Spalte kommt eine Ziffer. 4 m sind 400 cm, 0 dm sind 0 cm, dazu 6 cm. "
    "Zusammen 400 + 6 = 406 cm. Die 0 hält die Spalte dm frei.",
    [(46, "Die 0 in der Spalte dm weggelassen", "4 * 10 + 6"),
     (4060, "Eine Spalte zu viel angehängt, als ginge die Tafel bis mm", "4060")], einheit="cm"),
    form="bruecke", regel=GR, lehrplan=LP, idee="einheitentafel_lesen", bauplan="d", schema=False, alt=None,
    bestand="themen laenge (Erklärung) „Einheitentafel: eine Tabelle mit einer Spalte je Einheit“",
    unterschied="Dort wird die Tafel erklärt; hier aus einer beschriebenen Tafel mit einer 0 in der Mitte abgelesen. Warum kein Schema: Die Tafel ist nur beschrieben, man muss sie sich vorstellen; die 0 ist der Prüfpunkt.")
neu(T, "laenge", "sicherung", "mehrschritt", Z(
    "Am Wegweiser steht: Zur Hütte 2 km 80 m. Gib diese Strecke nur in Metern an.",
    2080, "2 * 1000 + 80", lambda: 2000 + 80,
    "1 km = 1 000 m, also 2 km = 2 000 m. Dazu kommen 80 m: 2 000 + 80 = 2 080 m.",
    [(280, "Mit 1 km = 100 m gerechnet: 2 · 100 + 80", "2 * 100 + 80"),
     (2800, "Die 80 m als 800 m eingetragen: 2 000 + 800", "2 * 1000 + 800")], einheit="m"),
    form="verfahren_waehlen", regel=GR, lehrplan=LP, idee="km_und_m_zusammen", bauplan="d", schema=True, alt=None,
    bestand="rollend-4 „Kim rechnet 3 km 40 m in Meter um …“",
    unterschied="Geübte Umrechnung mit gemischter Angabe. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "laenge", "sicherung", "begruenden", W(
    "Eine Länge wird von Metern in Zentimeter umgerechnet. Was passiert mit der Zahl vor der Einheit?",
    "Sie wird 100-mal so groß.",
    [("Sie wird 100-mal so klein.", "Die Richtung verwechselt: In die kleinere Einheit nimmt man mal, nicht geteilt", None),
     ("Sie wird 10-mal so groß.", "Nur eine Spalte weit gerechnet, bis dm", None),
     ("Sie bleibt gleich, nur die Einheit ändert sich.", "Gedacht, eine Länge bleibe gleich, also auch die Zahl; gleich bleibt aber nur die Länge selbst", None)],
    "Zentimeter sind die kleinere Einheit, 1 m = 100 cm. In jeden Meter passen 100 Zentimeter. "
    "Darum braucht man 100-mal so viele: Die Zahl wird 100-mal so groß, die Länge bleibt dieselbe. Beispiel: 3 m = 300 cm.",
    3 * 100 == 300), regel=GR, lehrplan=LP, idee="zahl_und_einheit_gegenlaeufig", bauplan="a", schema=False, alt=None,
    bestand="themen laenge (Erklärung) „In die kleinere Einheit nimmst du mal, in die größere teilst du“",
    unterschied="Dort als Regel; hier wird gefragt, was mit der Zahl geschieht, wenn die Länge gleich bleibt (Zahl und Einheit gegenläufig). Warum kein Schema: Kein Rechnen, eine allgemeine Begründung.")
# ═════════ zeit ═════════
neu(T, "zeit", "test", "transfer", Z(
    "Ein Nachtzug fährt um 21:45 Uhr ab und kommt am nächsten Morgen um 6:20 Uhr an. Wie viele Minuten dauert die Fahrt?",
    515, "15 + 8 * 60 + 20", lambda: (24 * 60 - (21 * 60 + 45)) + 6 * 60 + 20,
    "Bis zur vollen Stunde: von 21:45 Uhr bis 22:00 Uhr sind es 15 min. Von 22:00 Uhr bis 6:00 Uhr sind es 8 h, das sind 8 · 60 = 480 min. "
    "Von 6:00 Uhr bis 6:20 Uhr kommen 20 min dazu. Zusammen 15 + 480 + 20 = 515 min.",
    [(500, "Die Minuten bis zur nächsten vollen Stunde vergessen: 8 · 60 + 20", "8 * 60 + 20"),
     (835, "Die Stunde mit 100 Minuten gerechnet: 8 · 100 + 15 + 20", "8 * 100 + 15 + 20")], einheit="min"),
    regel=GR, lehrplan=LP, idee="ueber_mitternacht", bauplan="h", schema=False, alt=None,
    bestand="themen zeit (Test) „Ein Film beginnt um 14:35 Uhr und dauert 1 h 20 min. Wann endet er?“; rollend-2 „Von 9:40 Uhr bis 11:15 Uhr: Bis 10:00 Uhr sind es ① min …“",
    unterschied="Dort innerhalb eines Tages und mit vorgegebenen Schritten; hier über Mitternacht und in Minuten, die Schritte muss man selbst wählen. Warum kein Schema: Kein Bestandsformat, der Weg über die volle Stunde ist nicht vorgegeben.")
neu(T, "zeit", "korrektur", "umkehr", Z(
    "Ein Kind rechnet die Dauer von 9:50 Uhr bis 11:20 Uhr so: 1 120 − 950 = 170, also 1 h 70 min. Wie viele Minuten dauert es wirklich?",
    90, "10 + 60 + 20", lambda: (11 * 60 + 20) - (9 * 60 + 50),
    "Eine Stunde hat 60 Minuten, nicht 100. Bis zur vollen Stunde: von 9:50 Uhr bis 10:00 Uhr sind es 10 min, bis 11:00 Uhr noch 60 min, bis 11:20 Uhr noch 20 min. "
    "Zusammen 10 + 60 + 20 = 90 min.",
    [(170, "Wie das Kind die Uhrzeiten wie gewöhnliche Zahlen abgezogen", "1120 - 950"),
     (130, "Aus 1 h 70 min einfach 60 + 70 Minuten gemacht", "60 + 70")], einheit="min"),
    regel=GR, lehrplan=LP, idee="stunde_hat_60", bauplan="b", schema=False, alt=None,
    bestand="themen zeit (Fehlerbild) „Uhrzeiten wie normale Zahlen abziehen: 2 015 − 1 840 = 175“; rollend-4 „Ein Zug fährt um 9:50 Uhr ab und kommt um 12:20 Uhr an …“",
    unterschied="Dort ist der Fehler erklärt oder ein Weg gefragt; hier ist der Fehlweg gegeben, und ein Fehlbild deutet das falsche Ergebnis weiter. Warum kein Schema: Der Fehlweg lenkt ab, die volle Stunde muss man selbst einsetzen.")
neu(T, "zeit", "korrektur", "darstellung", W(
    "Bis zum Abflug um 13:05 Uhr sind es noch 2 h 40 min. Wie spät ist es jetzt? Tipp: Rechne erst die 2 Stunden zurück, dann die 40 Minuten über die volle Stunde.",
    "10:25 Uhr",
    [("10:65 Uhr", "Uhrzeit wie eine Zahl gerechnet: 1 305 − 240 = 1 065; eine Stunde hat aber nur 60 Minuten", 1305 - 240 == 1065),
     ("11:25 Uhr", "Nur 1 h 40 min abgezogen statt 2 h 40 min", None),
     ("15:45 Uhr", "Dazugezählt statt abgezogen: 13:05 Uhr + 2 h 40 min", None)],
    "Rückwärts in Schritten: 13:05 Uhr minus 2 h ist 11:05 Uhr. Dann noch 40 min zurück: bis 11:00 Uhr sind es 5 min, es fehlen noch 35 min. "
    "11:00 Uhr minus 35 min ist 10:25 Uhr. Probe: von 10:25 Uhr bis 11:00 Uhr 35 min, bis 13:00 Uhr 2 h, bis 13:05 Uhr 5 min; zusammen 2 h 40 min.",
    (13 * 60 + 5) - (2 * 60 + 40) == 10 * 60 + 25), form="umkehren", regel=GR, lehrplan=LP, idee="zeitpunkt_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="rollend-2 „Ein Film dauert 1 h 50 min und endet um 21:15 Uhr. Wann hat er begonnen?“",
    unterschied="Ähnliche Bauart wie rollend-2 (rückwärts), hier mit Wahl unter Uhrzeiten, deren Ablenker je eine Verwechslung zeigen (100 Minuten, eine Stunde zu wenig, Richtung). Warum kein Schema: Rückwärts über die volle Stunde, nicht direkt ablesbar.")
neu(T, "zeit", "sicherung", "mehrschritt", Z(
    "Eine Eieruhr läuft 15 min. Wie viele Sekunden sind das?",
    900, "15 * 60", lambda: 15 * 60,
    "1 min = 60 s. 15 min sind 15-mal so viel: 15 · 60 = 900 s. Mit 100 Sekunden je Minute käme man auf zu viel.",
    [(1500, "Mit 100 Sekunden je Minute gerechnet: 15 · 100", "15 * 100"),
     (150, "Mit 10 Sekunden je Minute gerechnet: 15 · 10", "15 * 10")], einheit="s"),
    form="verfahren_waehlen", regel=GR, lehrplan=LP, idee="minuten_in_sekunden", bauplan="d", schema=True, alt=None,
    bestand="themen zeit „Wie viele Sekunden sind … min?“ (Übungen)",
    unterschied="Geübte Umrechnung. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "zeit", "sicherung", "transfer", Z(
    "Lea übt am Montag 1 h 50 min und am Dienstag 1 h 30 min Klavier. Wie viele Minuten fehlen ihr noch bis zu 4 Stunden?",
    40, "4 * 60 - (60 + 50 + 60 + 30)", lambda: 4 * 60 - (110 + 90),
    "Montag und Dienstag zusammen: 1 h 50 min + 1 h 30 min = 2 h 80 min. 80 min sind 1 h 20 min, also 3 h 20 min. "
    "Bis 4 h fehlen 40 min. In Minuten: 110 + 90 = 200 min, 4 h = 240 min, 240 − 200 = 40.",
    [(120, "Die Stunde wie hundert Minuten gerechnet: 400 − 280", "400 - 280"),
     (100, "Eine der beiden Stunden vergessen: 240 − 140", "240 - 140")], einheit="min"),
    regel=GR, lehrplan=LP, idee="minuten_ueber_60", bauplan="e", schema=False, alt=None,
    bestand="themen zeit (Erklärung) „1 h = 60 min“; rollend-12 „Weg A: Ergänze bis zur vollen Stunde …“",
    unterschied="Dort eine Zeitspanne zwischen zwei Uhrzeiten; hier werden zwei Zeitspannen addiert (80 min über eine Stunde) und mit einer dritten verglichen. Warum kein Schema: Mehrere Schritte, kein Bestandsformat.")
# ═════════ kommaschreibweise ═════════
neu(T, "kommaschreibweise", "test", "rueckwaerts", Z(
    "Ein Paket wiegt 3,080 kg. Wie viele Gramm fehlen bis 4 kg?",
    920, "4000 - 3080", lambda: 4000 - (3 * 1000 + 80),
    "Bei kg und g gibt es drei Stellen hinter dem Komma: 3,080 kg = 3 kg 80 g = 3 080 g. "
    "4 kg = 4 000 g. Es fehlen 4 000 − 3 080 = 920 g.",
    [(200, "Die Ziffern hinter dem Komma als Zehntel gelesen, also 3 800 g: 4 000 − 3 800", "4000 - 3800"),
     (20, "Nur mit den Ziffern hinter dem Komma gerechnet: 100 − 80", "100 - 80")], einheit="g"),
    regel=SW, lehrplan=LP, idee="drei_stellen_bei_kg", bauplan="c", schema=False, alt=None,
    bestand="themen kommaschreibweise (Test) „Rechne um: 21,866 t = ? kg“; rollend-12 „Tim rechnet: 3,08 kg sind 3 kg 8 g …“",
    unterschied="Dort wird umgerechnet oder eine fertige Umrechnung geprüft; hier muss man die Stellenzahl selbst richtig deuten und danach den Rest bis 4 kg bestimmen. Warum kein Schema: Zwei Schritte, die 0 an der dritten Stelle muss man selbst ergänzen.")
neu(T, "kommaschreibweise", "korrektur", "umkehr", Z(
    "Ein Kind schreibt 3 m 5 cm in Kommaschreibweise als 3,5 m. Wie viele Zentimeter sind 3,5 m wirklich?",
    350, "3 * 100 + 50", lambda: int(3.5 * 100),
    "Bei m und cm gibt es zwei Stellen hinter dem Komma. 3,5 m = 3,50 m = 3 m 50 cm = 350 cm. "
    "3 m 5 cm wären 3,05 m. Wie beim Geld: 3,50 € sind nicht 3,05 €.",
    [(305, "Wie das Kind 3,5 m als 3 m 5 cm gelesen", "300 + 5"),
     (35, "Das Komma einfach weggelassen", "35")], einheit="cm"),
    regel=SW, lehrplan=LP, idee="komma_fuenf_ist_fuenfzig", bauplan="b", schema=False, alt=None,
    bestand="themen kommaschreibweise (Fehlerbild) „3 m 5 cm = 3,5 m ist falsch. 3,5 m sind 3 m 50 cm“; rollend-2 „Mia schreibt: 4 m 7 cm = 4,7 m. Was stimmt?“",
    unterschied="Dort wird die Schreibweise beurteilt; hier wird gefragt, welche Länge das Kind tatsächlich geschrieben hat (Zurückrechnen). Warum kein Schema: Gefragt ist die Folge des Fehlers in Zentimetern.")
neu(T, "kommaschreibweise", "korrektur", "darstellung", W(
    "Wie schreibt man 7 € 6 ct mit Komma?",
    "7,06 €",
    [("7,6 €", "Für die Cent nur eine Stelle hinter dem Komma; 7,6 € sind 7 € 60 ct", None),
     ("70,6 €", "Die 7 Euro als 70 gelesen", None),
     ("706 €", "Das Komma vergessen; 706 € sind viel mehr", None)],
    "1 € = 100 ct, darum gibt es zwei Stellen für die Cent. 6 ct stehen als 06 hinter dem Komma: 7,06 €. "
    "7,6 € wären 7 € 60 ct.",
    7 * 100 + 6 == 706), regel=SW, lehrplan=LP, idee="geld_zwei_stellen", bauplan="d", schema=True, alt=None,
    bestand="themen kommaschreibweise (Erklärung) „Auf dem Preisschild steht 4,07 €: 4 Euro und 7 Cent“",
    unterschied="Nachbau des Beispiels aus der Erklärung mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "kommaschreibweise", "sicherung", "darstellung", W(
    "Vier Bänder haben diese Längen. Welches Band ist am längsten?",
    "254 cm",
    [("2,5 m", "Wegen der großen Ziffer 5 hinter dem Komma gewählt; 2,5 m sind 250 cm", 250 < 254),
     ("2 m 45 cm", "Wegen der zwei Einheiten für lang gehalten; das sind 245 cm", 245 < 254),
     ("2,05 m", "2,05 m für 2 m 50 cm gehalten; es sind 205 cm", 205 < 254)],
    "Alles in Zentimeter: 2,5 m = 250 cm, 2 m 45 cm = 245 cm, 254 cm, 2,05 m = 205 cm. "
    "Am längsten ist das Band mit 254 cm.",
    254 > max(250, 245, 205)), regel=SW, lehrplan=LP, idee="laengen_in_einer_einheit_vergleichen", bauplan="g", schema=False, alt=None,
    bestand="rollend-2 „Welche Länge ist am größten?“",
    unterschied="Ähnliche Bauart wie rollend-2, hier mit 2,5 m gegen 2,05 m gegen 254 cm, sodass die Stellen hinter dem Komma den Ausschlag geben. Warum kein Schema: Kein Ausrechnen, sondern Deuten der Kommaschreibweise.")
neu(T, "kommaschreibweise", "sicherung", "begruenden", W(
    "Schreibt man eine Masse in Kilogramm genau bis auf das Gramm, stehen drei Stellen hinter dem Komma. Schreibt man eine Länge in Metern genau bis auf den Zentimeter, sind es nur zwei. Warum?",
    "Weil 1 kg = 1 000 g sind, aber 1 m = 100 cm.",
    [("Weil Gramm kleiner sind als Zentimeter.", "Masse und Länge verglichen; die Stellen hängen an der Umrechnungszahl", None),
     ("Weil man Massen genauer messen muss als Längen.", "Gedacht, die Genauigkeit entscheide; es entscheidet die Umrechnungszahl", None),
     ("Weil 1 kg = 100 g sind und das Komma eine Stelle braucht.", "Die Umrechnungszahl bei Massen falsch erinnert; sie ist 1 000", None)],
    "So viele Nachkommastellen, wie die Umrechnungszahl Nullen hat. 1 000 hat drei Nullen: 1 kg = 1 000 g, drei Stellen. "
    "100 hat zwei Nullen: 1 m = 100 cm, zwei Stellen.",
    True), regel=SW, lehrplan=LP, idee="nullen_der_umrechnungszahl", bauplan="a", schema=False, alt=None,
    bestand="themen kommaschreibweise (Erklärung) „Bei m und cm sind es zwei Stellen, bei kg und g drei“",
    unterschied="Dort als Regel; hier wird nach dem Grund gefragt (Umrechnungszahl), alle Optionen begründen mit „weil“. Warum kein Schema: Begründung statt Rechnung.")
# ═════════ massstab ═════════
neu(T, "massstab", "test", "rueckwaerts", Z(
    "Zwei Orte sind in Wirklichkeit 6 km voneinander entfernt. Auf einer Karte sind sie 12 cm auseinander. Die Karte hat den Maßstab 1 : □. Welche Zahl gehört in das Kästchen?",
    50000, "6 * 1000 * 100 // 12", lambda: (6 * 100000) // 12,
    "Beim Maßstab 1 : n gilt: Wirklichkeit = Kartenlänge · n. Beide Längen müssen in derselben Einheit stehen: 6 km = 6 000 m = 600 000 cm. "
    "600 000 cm = 12 cm · n, also n = 600 000 : 12 = 50 000. Probe: 12 cm · 50 000 = 600 000 cm = 6 km.",
    [(500, "Die 6 km nur in Meter umgerechnet: 6 000 : 12", "6 * 1000 // 12"),
     (2, "Kartenlänge durch die Kilometer geteilt, ohne Einheiten anzugleichen: 12 : 6", "12 // 6")]),
    regel=GR, lehrplan=LP, idee="massstab_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="themen massstab (Test) „Maßstab 1 : 5 000. Auf der Karte misst ein Weg 15 cm …“; rollend-2 „Zwei Orte liegen 4 km auseinander. Wie viele Zentimeter sind das auf einer Karte im Maßstab 1 : 50 000?“",
    unterschied="Dort ist der Maßstab gegeben; hier wird er aus Wirklichkeit und Karte zurückgerechnet, mit zwei Umrechnungsstufen. Warum kein Schema: Umkehrung der geübten Richtung.")
neu(T, "massstab", "korrektur", "umkehr", Z(
    "Auf einer Karte im Maßstab 1 : 20 000 ist ein Weg 5 cm lang. Ein Kind rechnet 20 000 : 5 = 4 000 und sagt: „Der Weg ist 4 000 cm lang.“ Wie viele Meter ist der Weg wirklich lang?",
    1000, "5 * 20000 // 100", lambda: 5 * 20000 // 100,
    "Auf der Karte ist alles kleiner, draußen also größer: Wirklichkeit = Kartenlänge · 20 000. 5 cm · 20 000 = 100 000 cm. "
    "100 000 cm = 1 000 m. Das Kind hat geteilt statt malgenommen.",
    [(40, "Wie das Kind geteilt und dann in Meter umgerechnet: 4 000 : 100", "20000 // 5 // 100"),
     (100000, "Richtig malgenommen, aber in Zentimetern geantwortet", "5 * 20000")], einheit="m"),
    regel=GR, lehrplan=LP, idee="teilen_statt_mal", bauplan="b", schema=False, alt=None,
    bestand="themen massstab (Fehlerbild) „Mit dem Maßstab teilen statt malnehmen ist falsch“",
    unterschied="Dort als Merksatz; hier mit vorgegebenem Fehlweg und Umrechnung des Ergebnisses in Meter. Warum kein Schema: Der Fehlweg lenkt ab, und die Einheit der Antwort ist eine andere als die der Rechnung.")
neu(T, "massstab", "korrektur", "darstellung", Z(
    "Ein Bild im Maßstab 3 : 1 zeigt eine Muschel. Im Bild ist sie 15 cm lang. Wie viele Zentimeter ist die Muschel wirklich lang?",
    5, "15 // 3", lambda: next(w for w in range(1, 100) if 3 * w == 15),
    "Beim Maßstab 3 : 1 ist das Bild 3-mal so groß wie die Wirklichkeit. Also ist die Muschel wirklich 15 cm : 3 = 5 cm lang. "
    "Probe: 5 cm · 3 = 15 cm im Bild.",
    [(45, "Wie bei einer Karte malgenommen: 15 · 3", "15 * 3"),
     (12, "Den Maßstab abgezogen statt geteilt: 15 − 3", "15 - 3")], einheit="cm"),
    form="bruecke", regel=GR, lehrplan=LP, idee="vergroesserung_zurueck", bauplan="d", schema=False, alt=None,
    bestand="themen massstab (Erklärung) „Bei 10 : 1 ist das Bild 10-mal so groß“; rollend-2 „Ein Käfer ist in einem Buch im Maßstab 5 : 1 abgebildet …“",
    unterschied="Ähnlich zu rollend-2 (Vergrößerung), andere Zahlen; geprüft wird, dass bei einer Vergrößerung geteilt wird. Warum kein Schema: Richtung gegen die geübte Karten-Regel.")
neu(T, "massstab", "sicherung", "mehrschritt", Z(
    "Ein Stadtplan hat den Maßstab 1 : 10 000. Die Hauptstraße ist darauf 7 cm lang. Wie lang ist sie in Wirklichkeit, in Metern?",
    700, "7 * 10000 // 100", lambda: 7 * 10000 // 100,
    "Wirklichkeit = Kartenlänge · 10 000: 7 cm · 10 000 = 70 000 cm. 70 000 cm = 700 m.",
    [(70, "Von cm in m durch 1 000 geteilt: 70 000 : 1 000", "7 * 10000 // 1000"),
     (70000, "In Zentimetern geantwortet", "7 * 10000")], einheit="m"),
    form="verfahren_waehlen", regel=GR, lehrplan=LP, idee="karte_in_wirklichkeit", bauplan="d", schema=True, alt=None,
    bestand="rollend-4 „Auf einer Karte 1 : 25 000 sind zwei Orte 6 cm voneinander entfernt …“",
    unterschied="Geübtes Verfahren mit anderen Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "massstab", "sicherung", "begruenden", Z(
    "Karte A hat den Maßstab 1 : 10 000, Karte B den Maßstab 1 : 50 000. Derselbe Weg ist auf beiden Karten eingezeichnet. Überlege, wie viele cm draußen 1 cm auf jeder Karte sind. Wievielmal so lang ist der Weg auf Karte A wie auf Karte B?",
    5, "50000 // 10000", lambda: (500000 // 10000) // (500000 // 50000),
    "Auf A ist 1 cm draußen 10 000 cm, auf B sind es 50 000 cm. B verkleinert also 5-mal so stark wie A. "
    "Derselbe Weg ist darum auf A 5-mal so lang wie auf B. Beispiel: 5 000 m sind auf A 50 cm, auf B 10 cm, und 50 : 10 = 5.",
    [(4, "Den Unterschied der Maßstabszahlen genommen: (50 000 − 10 000) : 10 000", "(50000 - 10000) // 10000"),
     (1, "Gedacht, derselbe Weg sei auf beiden Karten gleich lang", "1")], platz_halten=True),
    regel=GR, lehrplan=LP, idee="zwei_massstaebe_vergleichen", bauplan="g", schema=False, alt=None,
    bestand="themen massstab (Erklärung) „Maßstab: sagt, wie stark eine Karte verkleinert ist“",
    unterschied="Dort eine Karte; hier zwei Karten verglichen, ohne die Länge des Wegs zu kennen. Fassung nach Urteil 1284 als eine Zahl (keine Optionen mit richtigem Teilurteil). Warum kein Schema: Vergleich ohne Ausrechnen einer Länge.")
