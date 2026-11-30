T = "gleichungen.formeln"
LP = "M8 1 Funktion und Term (Formeln nach einer Größe auflösen, Umstellungen prüfen, fehlende Maße)"
# Welle 2, Kind 2 (Klasse 8). Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema (höchstens eine Schema-Aufgabe je Lernziel, nie der Test).
# Die Einheit steht (noch) nicht in inhalte/plan/rollend-einheiten.json; bauen.py nimmt dann die Etappen der Lernkarte (5 Lernziele, ⌈5/2⌉ = 3).
# Wortlisten, Blindlösung und Tabelle je Aufgabe: bericht-welle2-gleichungen.formeln.md. Regel-Kennung: im Regelbezug offen, darum keine.

ABG[(T, "ein_schritt")] = "Die Übungen stellen eine Formel in einem Schritt um; hier wird mit der Umstellung eine Was-wäre-wenn-Frage beantwortet, die Umkehrrechnung bei „minus“ an der zweiten Stelle angewandt und eine Umstellung begründet."
ABG[(T, "pruefen")] = "Die Übungen prüfen eine Umstellung mit Zahlen; hier werden mehrere Umstellungen verglichen (auch gleichwertige in anderer Form), Zahlen gesucht, bei denen eine falsche Umstellung zufällig passt, und eine fehlerhafte Probe untersucht."
ABG[(T, "geometrie")] = "Die Übungen berechnen ein fehlendes Maß; hier wird untersucht, wie sich ein Maß ändert, wenn ein anderes geändert wird, Dreieck und Parallelogramm verglichen, eine Umstellung mit Klammer beurteilt und mit zwei Grundseiten desselben Dreiecks gerechnet."

OBST = "An der Obsttheke gilt P = k · m: P ist der Preis in €, k der Preis für 1 kg in €, m die Menge in kg."

# ───────── ein_schritt ─────────
# Test (Stufe 3): Was-wäre-wenn – zweimal umstellen
neu(T, "ein_schritt", "test", "parameter", Z(
    f"{OBST} Für 15 € bekommt man 3 kg Äpfel. Dann steigt der Preis für 1 kg um 1 €. Wie viel kg Äpfel bekommt man jetzt für 15 €?",
    2.5, "15 / (15 / 3 + 1)", next(F(m, 4) for m in range(1, 400) if (F(15, 3) + 1) * F(m, 4) == 15),
    "Zuerst der alte Preis für 1 kg: P = k · m nach k umstellen, k = P : m = 15 : 3 = 5 €. Neu kostet 1 kg 5 + 1 = 6 €. "
    "Dann nach m umstellen: m = P : k = 15 : 6 = 2,5 kg. Probe: 6 · 2,5 = 15.",
    [B("3 - 1", "geglaubt, die Menge sinke um so viel, wie der Preis für 1 kg steigt"),
     B("15 * (15 / 3 + 1)", "nicht umgestellt, sondern m = P · k gerechnet: 15 · 6"),
     B("15 / (3 + 1)", "Menge und Preis für 1 kg verwechselt: 3 + 1 = 4 und dann 15 : 4")], einheit="kg"),
    lp=LP, idee="was_waere_wenn", schema=False)
# Korrektur 1 (Stufe 2): Schema-Aufgabe des Lernziels – umstellen und einsetzen
neu(T, "ein_schritt", "korrektur", "einkleidung", Z(
    "Beim Tanken gilt K = p · V: K sind die Kosten in €, p ist der Preis für 1 Liter in €, V ist die getankte Menge in Litern. Lisa zahlt 54 € bei einem Preis von 1,80 € für 1 Liter. Wie viele Liter hat sie getankt?",
    30, "540 / 18", F(54) / F("1.8"),
    "V wird mit p malgenommen. Die Umkehrrechnung ist: durch p teilen. V = K : p = 54 : 1,80 = 30 Liter. Probe: 1,80 · 30 = 54.",
    [B("54 * 1.8", "nicht umgestellt: V = K · p gerechnet"),
     B("54 - 1.8", "mal mit minus rückgängig gemacht statt mit geteilt")], einheit="Liter"),
    lp=LP, idee="tanken_umstellen", schema=True)
# Korrektur 2 (Stufe 2): umkehren – „minus K“ an der zweiten Stelle
neu(T, "ein_schritt", "korrektur", "umkehr", Z(
    "Für einen Verkaufsstand gilt G = E − K: G ist der Gewinn, E sind die Einnahmen und K die Kosten, alles in €. Ein Stand hat 140 € eingenommen und 85 € Gewinn gemacht. Wie hoch waren die Kosten?",
    55, "140 - 85", next(k for k in range(0, 300) if 140 - k == 85),
    "Gesucht ist K. Es wird von E abgezogen. Wer von 140 € Einnahmen etwas abzieht und 85 € übrig behält, hat 140 − 85 = 55 € abgezogen: K = E − G = 55 €. "
    "Probe: 140 − 55 = 85. Aus „− K“ wird hier nicht einfach „+“: K = E + G wäre 225 €, mehr als die ganzen Einnahmen.",
    [B("140 + 85", "aus „minus K“ einfach „plus“ gemacht: K = E + G"),
     B("85 - 140", "in der falschen Reihenfolge abgezogen: K = G − E")], einheit="€"),
    form="umkehren", lp=LP, idee="minus_an_zweiter_stelle", schema=False)
# Sicherung 1 (Stufe 3): eine Umstellung begründen
neu(T, "ein_schritt", "sicherung", "begruenden", W(
    "Für den Preis pro Person gilt p = K : n: K sind die Gesamtkosten in €, n ist die Anzahl der Personen. Die Formel soll nach K umgestellt werden. Welche Aussage stimmt?",
    "K = p · n, denn K wird durch n geteilt, und das macht man mit „mal n“ rückgängig.",
    [("K = p : n, denn beim Umstellen bleibt das Rechenzeichen erhalten.", "geglaubt, das Rechenzeichen bleibe; die Umkehrrechnung von geteilt ist mal"),
     ("K = n : p, denn beim Umstellen tauschen die beiden anderen Größen ihren Platz.", "geglaubt, man tausche nur Buchstaben; mit K = 20 und n = 4 ist p = 5, aber n : p = 0,8"),
     ("K = p − n, denn die Umkehrrechnung von geteilt ist minus.", "die Umkehrrechnungen verwechselt: geteilt macht man mit mal rückgängig, minus mit plus")],
    "In p = K : n wird K durch n geteilt. Die Umkehrrechnung ist mal n, auf beiden Seiten: p · n = K. Probe: K = 20 und n = 4 geben p = 5, und 5 · 4 = 20. "
    "Mit K = p : n käme 1,25 heraus, mit n : p käme 0,8 heraus, mit p − n käme 1 heraus.",
    lambda: F(20, 4) == 5 and 5 * 4 == 20 and F(5, 4) != 20 and F(4, 5) != 20 and 5 - 4 != 20, pos=3),
    lp=LP, idee="umstellung_begruenden", schema=False)
# Sicherung 2 (Stufe 2): Umkehrrechnung auch für Änderungen
neu(T, "ein_schritt", "sicherung", "mehrschritt", L(
    "Für eine Kette aus gleichen Perlen gilt m = 4 · n: m ist die Masse der Kette in g, n die Anzahl der Perlen. Eine Kette wiegt 96 g. Wie viele Perlen hat sie? "
    "Und wie viele Perlen mehr hat eine Kette aus denselben Perlen, die 20 g schwerer ist?",
    "□ Perlen; □ Perlen mehr", [24, 5], ["96 / 4", "20 / 4"], [next(n for n in range(1, 200) if 4 * n == 96), next(n for n in range(1, 200) if 4 * n == 116) - 24],
    "n wird mit 4 malgenommen, also durch 4 teilen: n = m : 4 = 96 : 4 = 24 Perlen. Die schwerere Kette wiegt 116 g, also 116 : 4 = 29 Perlen, das sind 5 mehr. "
    "Kürzer: Jede Perle wiegt 4 g, 20 g mehr sind 20 : 4 = 5 Perlen mehr.",
    {0: [(384, "nicht umgestellt: 96 · 4", "96 * 4"),
         (92, "mal mit minus rückgängig gemacht: 96 − 4", "96 - 4")],
     1: [(20, "die 20 g mehr als 20 Perlen mehr gelesen", "20"),
         (80, "20 mit 4 malgenommen statt geteilt", "20 * 4")]}),
    form="umkehren", lp=LP, idee="aenderung_umstellen", schema=False)

# ───────── pruefen ─────────
# Test (Stufe 3): zwei ähnlich aussehende Umstellungen – mit der Probe selbst entscheiden, welche falsch ist
neu(T, "pruefen", "test", "transfer", L(
    "Ein Taxi kostet 6 € Grundgebühr und 3 € für jeden Kilometer. Darum gilt K = 6 + 3 · s: K sind die Kosten in €, s ist die Strecke in km. "
    "Ida stellt nach s um und schreibt s = K : 3 − 2. Ben schreibt s = K : 3 − 6. Eine Fahrt hat 30 € gekostet. Welche Strecke liefert Idas Umstellung, welche Bens Umstellung? "
    "Mache mit beiden Strecken die Probe in K = 6 + 3 · s. Um wie viele € verfehlt die falsche Umstellung die 30 €?",
    "Idas Umstellung: s = □ km; Bens Umstellung: s = □ km; die falsche Umstellung verfehlt die 30 € um □ €", [8, 4, 12], ["30 / 3 - 2", "30 / 3 - 6", "30 - (6 + 3 * 4)"],
    [F(30, 3) - 2, F(30, 3) - 6, next(abs(30 - (6 + 3 * s_)) for s_ in (F(30, 3) - 2, F(30, 3) - 6) if 6 + 3 * s_ != 30)],
    "Idas Umstellung: 30 : 3 − 2 = 10 − 2 = 8 km. Bens Umstellung: 30 : 3 − 6 = 10 − 6 = 4 km. Probe: 6 + 3 · 8 = 30, das passt; 6 + 3 · 4 = 18, das passt nicht. "
    "Bens Umstellung ist falsch, sie verfehlt die 30 € um 30 − 18 = 12 €. Richtig umgestellt ist s = (K − 6) : 3. Teilt man zuerst durch 3, muss man auch die Grundgebühr durch 3 teilen: "
    "(K − 6) : 3 = K : 3 − 6 : 3 = K : 3 − 2. Darum stimmt Idas Umstellung, obwohl sie wie das falsche Muster „K : p − G“ der Lernkarte aussieht: Sie zieht nicht G = 6 ab, sondern 6 : 3 = 2. "
    "Bens Umstellung ist genau das falsche Muster.",
    {0: [(28, "30 − 2 gerechnet und das Teilen durch 3 vergessen", "30 - 2"),
         (4, "bei Ida wie bei Ben die ganze Grundgebühr 6 abgezogen", "30 / 3 - 6")],
     1: [(24, "30 − 6 gerechnet und das Teilen durch 3 vergessen", "30 - 6"),
         (8, "geglaubt, beide Umstellungen lieferten dasselbe, und Idas Ergebnis übernommen", "30 / 3 - 2")],
     2: [(18, "die Kosten der falschen Strecke statt des Unterschieds zu 30 € angegeben", "6 + 3 * 4"),
         (4, "den Unterschied der beiden Strecken statt den Unterschied der Kosten genommen", "8 - 4"),
         (6, "Punkt vor Strich nicht beachtet: (6 + 3) · 4 = 36 und 36 − 30", "(6 + 3) * 4 - 30")]}, hinweis="Je Lücke eine ganze Zahl."),
    form="zwei_wege", lp=LP, idee="ungewohnte_umstellung", schema=False)
# Korrektur 1 (Stufe 2): Schema-Aufgabe des Lernziels – Probe mit vorgegebener Zahl durchführen
neu(T, "pruefen", "korrektur", "einkleidung", L(
    "Für einen Fahrradverleih gilt K = 4 · t + 8: K sind die Kosten in €, t ist die Leihdauer in Stunden. Ein Kind stellt nach t um und erhält t = K : 4 − 8. "
    "Es macht die Probe mit t = 3. Welche Kosten K gehören zu t = 3, und welchen Wert liefert die Umstellung des Kindes für dieses K?",
    "K = □; die Umstellung liefert t = □", [20, -3], ["4 * 3 + 8", "20 / 4 - 8"], [4 * 3 + 8, F(4 * 3 + 8, 4) - 8],
    "K = 4 · 3 + 8 = 12 + 8 = 20 €. In die Umstellung des Kindes: 20 : 4 − 8 = 5 − 8 = −3. Herauskommen müsste 3, also ist die Umstellung falsch. "
    "Richtig ist rückwärts: zuerst die 8 abziehen, dann durch 4 teilen: t = (K − 8) : 4.",
    {0: [(36, "Punkt vor Strich nicht beachtet: (4 + 8) · 3 gerechnet", "(4 + 8) * 3"),
         (15, "alles addiert: 4 + 3 + 8", "4 + 3 + 8")],
     1: [(3, "statt der Umstellung des Kindes die richtige Umstellung (K − 8) : 4 benutzt", "(20 - 8) / 4"),
         (-5, "20 : (4 − 8) gerechnet", "20 / (4 - 8)")]}),
    form="bruecke", lp=LP, idee="probe_durchfuehren", schema=True)
# Korrektur 2 (Stufe 2): umkehren – bei welcher Zahl passt eine falsche Umstellung zufällig?
neu(T, "pruefen", "korrektur", "umkehr", Z(
    "Für ein gleichseitiges Dreieck mit der Seitenlänge a in cm gilt u = 3 · a; u ist der Umfang in cm. Ein Kind stellt falsch um und schreibt a = u − 10. "
    "Bei genau einer Seitenlänge a liefert diese falsche Umstellung trotzdem die richtige Seitenlänge. Bei welcher?",
    5, "10 / 2", next(F(a, 2) for a in range(1, 200) if 3 * F(a, 2) - 10 == F(a, 2)),
    "Zur Seitenlänge a gehört der Umfang 3 · a. Die falsche Umstellung liefert 3 · a − 10. Das ist a, wenn 3a − 10 = a ist, also 2a = 10 und a = 5. "
    "Probe: a = 5 gibt u = 15, und 15 − 10 = 5. Mit a = 4 gäbe es u = 12 und 12 − 10 = 2: Ein passendes Beispiel beweist also nichts. Richtig ist a = u : 3.",
    [B("10", "die 10 aus der falschen Umstellung genommen"),
     B("3 * 5", "den Umfang u statt der Seitenlänge a angegeben")], einheit="cm"),
    form="umkehren", lp=LP, idee="zufaellig_passend", schema=False)
# Sicherung 1 (Stufe 3): warum eine Probe mit 1 nichts zeigt
neu(T, "pruefen", "sicherung", "begruenden", W(
    f"{OBST} Mia stellt nach m um und schreibt m = k : P. Zur Probe wählt sie k = 3 und m = 1 und findet keinen Fehler. Welche Aussage stimmt?",
    "Die Umstellung ist falsch, denn mit m = 1 sind P und k gleich, und k : P ergibt dann zufällig 1.",
    [("Die Umstellung ist richtig, denn Mias Probe hat gepasst.", "geglaubt, eine passende Probe beweise die Umstellung; mit k = 3 und m = 2 ist P = 6 und k : P = 0,5"),
     ("Die Umstellung ist richtig, denn beim Umstellen vertauscht man die beiden anderen Größen.", "geglaubt, Umstellen heiße Buchstaben tauschen; richtig ist m = P : k"),
     ("Ob sie stimmt, kann man nicht wissen, denn eine Probe mit Zahlen zeigt nie einen Fehler.", "übersehen, dass eine Probe mit geeigneten Zahlen einen Fehler sicher zeigt, z. B. k = 3 und m = 2")],
    "Mit k = 3 und m = 1 ist P = 3 · 1 = 3. Dann ergibt k : P = 3 : 3 = 1, und das ist zufällig m. Darum soll man für die Probe keine 1 nehmen. "
    "Mit k = 3 und m = 2 ist P = 6, und k : P = 0,5 ist nicht 2: Die Umstellung ist falsch. Richtig ist m = P : k = 6 : 3 = 2.",
    lambda: F(3, 3 * 1) == 1 and F(3, 3 * 2) == F(1, 2) and F(3 * 2, 3) == 2, pos=1),
    lp=LP, idee="probe_mit_eins", schema=False)
# Sicherung 2 (Stufe 2): Fehler-Detektiv – der Fehler steckt in der Probe selbst
neu(T, "pruefen", "sicherung", "mehrschritt", L(
    "Jonas prüft die Umstellung s = (K − 6) : 2 der Formel K = 6 + 2 · s. Zeile 1: Ich wähle s = 4. Zeile 2: Dann ist K = 6 + 2 · 4 = 32. "
    "Zeile 3: In der Umstellung: (32 − 6) : 2 = 13. Zeile 4: 13 ist nicht 4, also ist die Umstellung falsch. In welcher Zeile steckt der erste Fehler, und welchen Wert hat K richtig?",
    "Fehler in Zeile □; richtig ist K = □", [2, 14], ["2", "6 + 2 * 4"], ["1 + 1", 6 + 2 * 4],
    "Zeile 1 ist erlaubt. In Zeile 2 hat Jonas erst 6 + 2 = 8 und dann 8 · 4 gerechnet; Punkt vor Strich verlangt 2 · 4 = 8 zuerst, also K = 6 + 8 = 14. "
    "Mit K = 14 ergibt die Umstellung (14 − 6) : 2 = 4. Die Umstellung ist richtig; falsch war die Probe. Zeile 3 und 4 folgen nur aus dem Fehler.",
    {0: [(4, "den Schluss in Zeile 4 für den ersten Fehler gehalten", "4"),
         (3, "die Rechnung in Zeile 3 für falsch gehalten; sie ist richtig gerechnet", "3")],
     1: [(32, "wie Jonas ohne Punkt vor Strich von links nach rechts gerechnet", "(6 + 2) * 4"),
         (24, "6 · 4 gerechnet", "6 * 4")]}),
    form="fehler_detektiv", lp=LP, idee="fehler_in_der_probe", schema=False)

# ───────── geometrie ─────────
# Test (Stufe 3): Höhe aus Fläche und Grundseite, dann Grundseite verdoppeln
neu(T, "geometrie", "test", "parameter", L(
    "Ein Dreieck hat den Flächeninhalt 30 cm² und eine 6 cm lange Grundseite. Wie lang ist die Höhe auf dieser Grundseite? "
    "Nun wird die Grundseite doppelt so lang; der Flächeninhalt soll gleich bleiben. Wie lang ist dann die Höhe?",
    "Höhe vorher: □ cm; Höhe nachher: □ cm", [10, 5], ["2 * 30 / 6", "2 * 30 / 12"], [next(h for h in range(1, 100) if F(6 * h, 2) == 30), next(h for h in range(1, 100) if F(12 * h, 2) == 30)],
    "A = g · h : 2 nach h umstellen: erst „: 2“ rückgängig machen, 2 · A = g · h, dann durch g teilen: h = 2 · A : g. Vorher: h = 60 : 6 = 10 cm. "
    "Nachher ist g = 12 cm: h = 60 : 12 = 5 cm. Doppelt so lange Grundseite bei gleicher Fläche heißt halb so hohe Höhe. Probe: 12 · 5 : 2 = 30.",
    {0: [(5, "das „: 2“ der Flächenformel vergessen: 30 : 6", "30 / 6"),
         (90, "nicht umgestellt, sondern eingesetzt: 30 · 6 : 2", "30 * 6 / 2")],
     1: [(20, "geglaubt, die Höhe werde mit der Grundseite doppelt so lang", "10 * 2"),
         (10, "geglaubt, die Höhe bleibe gleich", "10")]}),
    lp=LP, idee="grundseite_verdoppeln", schema=False)
# Korrektur 1 (Stufe 2): Schema-Aufgabe des Lernziels – Höhe aus Fläche und Grundseite
neu(T, "geometrie", "korrektur", "einkleidung", Z(
    "Für ein dreieckiges Sonnensegel braucht man 9 m² Stoff. Seine Kante an der Hauswand ist 4 m lang; sie ist die Grundseite. Wie weit reicht das Segel von der Hauswand weg, gemessen als Höhe auf dieser Grundseite?",
    4.5, "2 * 9 / 4", next(F(h, 2) for h in range(1, 100) if F(4 * F(h, 2), 2) == 9),
    "A = g · h : 2. Erst „: 2“ rückgängig machen: 2 · 9 = 18 = 4 · h. Dann durch 4 teilen: h = 18 : 4 = 4,5 m. Probe: 4 · 4,5 : 2 = 9.",
    [B("9 / 4", "das „: 2“ der Flächenformel vergessen"),
     B("9 * 4 / 2", "nicht umgestellt, sondern die Zahlen in die Formel eingesetzt"),
     B("9 * 4", "Fläche und Grundseite malgenommen")], einheit="m"),
    lp=LP, idee="segel_hoehe", schema=True)
# Korrektur 2 (Stufe 2): umkehren – Dreieck und Parallelogramm mit gleicher Fläche
neu(T, "geometrie", "korrektur", "umkehr", Z(
    "Zur Erinnerung: Für ein Parallelogramm gilt A = g · h. Ein Parallelogramm und ein Dreieck haben beide eine 6 cm lange Grundseite und beide den Flächeninhalt 36 cm². "
    "Um wie viel cm ist die Höhe des Dreiecks größer als die Höhe des Parallelogramms?",
    6, "2 * 36 / 6 - 36 / 6", next(h for h in range(1, 50) if F(6 * h, 2) == 36) - next(h for h in range(1, 50) if 6 * h == 36),
    "Parallelogramm: h = A : g = 36 : 6 = 6 cm. Dreieck: h = 2 · A : g = 72 : 6 = 12 cm. Die Höhe des Dreiecks ist um 12 − 6 = 6 cm größer, nämlich doppelt so groß. "
    "Ein Dreieck ist halb so groß wie ein Parallelogramm mit gleicher Grundseite und Höhe; für dieselbe Fläche braucht es darum die doppelte Höhe.",
    [B("36 / 6 - 36 / 6", "bei beiden Figuren h = A : g gerechnet und das „: 2“ beim Dreieck vergessen"),
     B("2 * 36 / 6", "die Höhe des Dreiecks statt des Unterschieds angegeben"),
     B("36 / 6 - 36 / 6 / 2", "beim Dreieck durch 2 geteilt statt mit 2 malgenommen")], einheit="cm"),
    form="umkehren", lp=LP, idee="dreieck_gegen_parallelogramm", schema=False)
# Sicherung 1 (Stufe 3): eine Umstellung mit drei Faktoren beurteilen (Klammer)
neu(T, "geometrie", "sicherung", "begruenden", W(
    "Zur Erinnerung: Für einen Quader mit der Länge a, der Breite b und der Höhe c gilt V = a · b · c. Nina stellt nach c um und schreibt ohne Klammer c = V : a · b. Welche Aussage stimmt?",
    "Nina hat sich vertan, denn ohne Klammer bedeutet V : a · b dasselbe wie (V : a) · b.",
    [("Nina hat recht, denn V : a · b bedeutet dasselbe wie V : (a · b).", "übersehen, dass ohne Klammer von links nach rechts gerechnet wird: erst V : a, dann mal b; richtig ist c = V : (a · b)"),
     ("Nina hat recht, denn bei Mal und Geteilt kommt es auf die Reihenfolge nicht an.", "geglaubt, bei Mal und Geteilt sei die Reihenfolge egal; 12 : 2 · 3 = 18, aber 12 : (2 · 3) = 2"),
     ("Nina hat recht, denn beim Umstellen darf man Klammern immer weglassen.", "geglaubt, Klammern seien beim Umstellen unnötig; 12 : 2 · 3 = 18, aber 12 : (2 · 3) = 2")],
    "Richtig ist c = V : (a · b): Man teilt durch das Produkt a · b. Ohne Klammer rechnet man von links nach rechts, erst V : a und dann mal b. "
    "Beispiel: a = 2, b = 3, c = 2 gibt V = 12; (12 : 2) · 3 = 18, aber 12 : (2 · 3) = 2.",
    lambda: F(12, 2) * 3 == 18 and F(12, 2 * 3) == 2, pos=2),
    lp=LP, idee="klammer_beim_teilen", schema=False)
# Sicherung 2 (Stufe 2): Darstellungswechsel – dieselbe Fläche mit einer anderen Grundseite
neu(T, "geometrie", "sicherung", "darstellung", L(
    "In einem Dreieck ist die Seite c 10 cm lang, und die Höhe auf c ist 6 cm lang. Die Seite a ist 12 cm lang. "
    "Die Höhe auf einer Seite ist der senkrechte Abstand der gegenüberliegenden Ecke von dieser Seite. Wie groß ist der Flächeninhalt des Dreiecks, und wie lang ist die Höhe auf der Seite a?",
    "Flächeninhalt: □ cm²; Höhe auf a: □ cm", [30, 5], ["10 * 6 / 2", "2 * 30 / 12"], [F(10 * 6, 2), next(h for h in range(1, 50) if F(12 * h, 2) == 30)],
    "Mit der Grundseite c: A = 10 · 6 : 2 = 30 cm². Dasselbe Dreieck hat mit der Grundseite a denselben Flächeninhalt: 30 = 12 · h : 2. "
    "Umstellen: h = 2 · 30 : 12 = 60 : 12 = 5 cm. Zu einer längeren Grundseite gehört bei gleicher Fläche eine kürzere Höhe.",
    {0: [(60, "das „: 2“ vergessen: 10 · 6", "10 * 6"),
         (36, "die Seite a mit der Höhe auf c malgenommen: 12 · 6 : 2", "12 * 6 / 2")],
     1: [(6, "geglaubt, jede Höhe eines Dreiecks sei gleich lang", "6"),
         (12, "die Seite a selbst als Höhe genommen", "12")]}),
    lp=LP, idee="zweite_grundseite", schema=False)
