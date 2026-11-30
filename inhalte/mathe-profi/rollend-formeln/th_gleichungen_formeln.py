T = "gleichungen.formeln"
GR = "rr.gegenrechnung"
RE = "id.flaeche_raum.aus_dem_rechteck"
GLEICH = "fb.gegenrechnung.gleiche_rechnung"
REIHE = "fb.gegenrechnung.reihenfolge_nicht_umgekehrt"
HALB = "fb.aus_dem_rechteck.halbieren_vergessen"
Z_PROBE = "Probe mit Zahlen prüft, ob die Gegenrechnung stimmt; der Katalog hat keine eigene Regel für die Probe"
OBST = "An der Obsttheke gilt P = k · m: P ist der Preis in €, k der Preis für 1 kg in €, m die Menge in kg."
# Je Etappe 8 Aufgaben: Lückenweg (Stufe 1, zählt nicht), Anwenden direkt (1), Anwenden Sache (2), Umkehren (2), Umkehren rückwärts (3),
# Verfahren wählen (2), Zwei Wege oder Brücke (2), Fehler-Detektiv (3). Wortlisten je Etappe: bericht-rollend-formeln.md.

# ───────── ein_schritt ─────────
neu(T, "ein_schritt", "lueckenweg", L(
    f"{OBST} Kirschen kosten 4 € für 1 kg. In P = k · m wird m mit k malgenommen; die Umkehrrechnung ist: durch k teilen. "
    "Für 28 € bekommst du m = 28 : 4 = ① kg. Für doppelt so viel Geld bekommst du ② kg.",
    "① = □; ② = □", [7, 14], ["28 / 4", "2 * {1}"], ["7", "14"],
    "Mal wird durch Geteilt rückgängig gemacht. Doppelt so viel Geld bei gleichem Preis heißt doppelt so viel Menge.",
    "m = P : k = 28 : 4 = 7 kg. Für 56 € bekommt man 56 : 4 = 14 kg, also doppelt so viel. Probe: 4 · 7 = 28.",
    {0: [(112, GLEICH, "dieselbe Rechnung wie in der Formel gemacht: 28 · 4 statt 28 : 4", "28 * 4"), (24, None, "mal mit minus rückgängig gemacht: 28 − 4", "28 - 4")],
     1: [(56, None, "das doppelte Geld als Menge genommen", "2 * 28"), (9, None, "zur Menge 2 addiert statt sie zu verdoppeln", "{1} + 2")]}), regel=GR)
neu(T, "ein_schritt", "anwenden", Z(
    "Ein Heft kostet 2,50 €. Für n Hefte zahlt man P = 2,5 · n Euro. Ida zahlt 22,50 €. Wie viele Hefte kauft sie?",
    9, "22.5 / 2.5", "225 / 25", "n wird mit 2,5 malgenommen. Welche Rechnung macht das rückgängig?",
    "n = P : 2,5 = 22,50 : 2,50 = 9 Hefte. Probe: 2,50 · 9 = 22,50.",
    [B("22.5 * 2.5", "dieselbe Rechnung wie in der Formel gemacht: 22,5 · 2,5", GLEICH), B("22.5 - 2.5", "mal mit minus rückgängig gemacht")], einheit="Hefte"), g="direkt", regel=GR)
neu(T, "ein_schritt", "anwenden", Z(
    "Eine Tischlerin sägt ein 3,6 m langes Brett in gleich lange Stücke von je 0,45 m, ohne Rest. Für die Brettlänge gilt L = n · s: L ist die Länge des Bretts, n die Zahl der Stücke, s die Länge eines Stücks. Wie viele Stücke bekommt sie?",
    8, "3.6 / 0.45", "360 / 45", "Stelle L = n · s nach n um. n wird mit s malgenommen.",
    "n = L : s = 3,6 : 0,45 = 360 : 45 = 8 Stücke. Probe: 8 · 0,45 = 3,6.",
    [B("3.6 * 0.45", "dieselbe Rechnung wie in der Formel gemacht", GLEICH), B("3.6 - 0.45", "mal mit minus rückgängig gemacht")], einheit="Stücke"), g="einkleidung", regel=GR)
neu(T, "ein_schritt", "umkehren", Z(
    "Für das Alter einer Mutter und ihrer Tochter gilt M = T + 28: M ist das Alter der Mutter, T das Alter der Tochter, beide in Jahren. Die Mutter ist 41 Jahre alt. Wie alt ist die Tochter?",
    13, "41 - 28", "41 - 28", "Zu T wird 28 addiert. Welche Rechnung macht das rückgängig?",
    "T = M − 28 = 41 − 28 = 13 Jahre. Probe: 13 + 28 = 41.",
    [B("41 + 28", "dieselbe Rechnung wie in der Formel gemacht: plus statt minus", GLEICH), B("28 - 41", "in der falschen Reihenfolge abgezogen")], einheit="Jahre"), g="umkehr", regel=GR)
neu(T, "ein_schritt", "umkehren", Z(
    "Für das Wechselgeld gilt W = B − P: W ist das Wechselgeld, B der bezahlte Betrag, P der Preis, alles in €. Tom bezahlt mit einem 20-€-Schein und bekommt 3,40 € zurück. Wie teuer war sein Einkauf?",
    16.6, "20 - 3.4", "20 - 3.4", "P wird von B abgezogen. Überlege: Was muss man von 20 € abziehen, damit 3,40 € übrig bleiben?",
    "Gesucht ist P. Von 20 € wurde P abgezogen, übrig sind 3,40 €. Also P = B − W = 20 − 3,40 = 16,60 €. Probe: 20 − 16,60 = 3,40. Aus „− P“ wird hier nicht einfach „+“.",
    [B("20 + 3.4", "aus „minus P“ einfach „plus“ gemacht: P = B + W", GLEICH), B("3.4 - 20", "in der falschen Reihenfolge abgezogen")], einheit="€"), g="rueckwaerts", regel=GR)
neu(T, "ein_schritt", "verfahren_waehlen", W(
    "Bei welcher Formel teilt man beim Umstellen nach x durch 5?",
    "y = 5 · x",
    [("y = x : 5", "hier wird x durch 5 geteilt; rückgängig macht man das mit mal 5"), ("y = x + 5", "hier wird 5 addiert; rückgängig macht man das mit minus 5"),
     ("y = x − 5", "hier wird 5 abgezogen; rückgängig macht man das mit plus 5")],
    "Durch 5 teilt man, wenn man ein „mal 5“ rückgängig machen muss.",
    "Die Umkehrrechnung von „mal 5“ ist „durch 5 teilen“. Nur in y = 5 · x wird x mit 5 malgenommen: x = y : 5. Bei y = x : 5 ist x = 5 · y, bei y = x + 5 ist x = y − 5, bei y = x − 5 ist x = y + 5.",
    lambda: [o for o in ("y = 5 · x", "y = x : 5", "y = x + 5", "y = x − 5") if all((lambda y: y / 5)(F(5) * x_) == x_ for x_ in (F(2), F(7))) and o == "y = 5 · x"] == ["y = 5 · x"]), g="mehrschritt", regel=GR)
neu(T, "ein_schritt", "zwei_wege", Z(
    "In eine Packung passen 6 Eier. Für G Eier in n vollen Packungen gilt G = 6 · n. Lina stellt zuerst nach n um und rechnet dann. Max setzt G = 72 ein und überlegt, welche Zahl mal 6 die 72 ergibt. Wie viele Packungen braucht man für 72 Eier?",
    12, "72 / 6", "72 / 6", "Beide Wege führen zur selben Zahl: n = G : 6 oder 6 · ? = 72.",
    "Lina: n = G : 6 = 72 : 6 = 12. Max: 6 · 12 = 72, also n = 12. Beide Wege ergeben 12 Packungen.",
    [B("72 * 6", "dieselbe Rechnung wie in der Formel gemacht", GLEICH), B("72 - 6", "mal mit minus rückgängig gemacht")], einheit="Packungen"), g="mehrschritt", regel=GR)
neu(T, "ein_schritt", "fehler_detektiv", FD(
    f"{OBST} Eli stellt nach k um:",
    [("k wird in der Formel mit m malgenommen.", True, True),
     ("Also gilt k = P · m.", False, True),
     ("Mit P = 12 und m = 3 ist k = 36.", True, F(12) * 3 == 36)],
    "Was macht ein „mal m“ rückgängig?",
    "Zeile 1 stimmt. In Zeile 2 hat Eli dieselbe Rechnung noch einmal gemacht. Richtig ist k = P : m, mit den Zahlen k = 12 : 3 = 4 € für 1 kg. Zeile 3 rechnet mit der falschen Formel richtig weiter."), regel=GR)

# ───────── zwei_schritte ─────────
neu(T, "zwei_schritte", "lueckenweg", L(
    "Ein Taxi kostet 3 € Grundgebühr und 2 € für jeden Kilometer: K = 3 + 2 · s (K in €, s in km). Du hast 19 € bezahlt. Gehe rückwärts vor. Zuerst die Grundgebühr abziehen: 19 − 3 = ①. Dann durch 2 teilen: s = ② km.",
    "① = □; ② = □", [16, 8], ["19 - 3", "{1} / 2"], ["16", "8"],
    "Was zuletzt dazukam, kommt zuerst weg: erst die Grundgebühr, dann das „mal 2“.",
    "19 − 3 = 16, dann 16 : 2 = 8 km. Probe: 3 + 2 · 8 = 19.",
    {0: [(22, GLEICH, "die Grundgebühr addiert statt abgezogen", "19 + 3")],
     1: [(32, GLEICH, "mit 2 malgenommen statt geteilt", "{1} * 2"), (6.5, REIHE, "erst geteilt, dann die Grundgebühr abgezogen: 19 : 2 − 3", "19 / 2 - 3")]}), regel=GR)
neu(T, "zwei_schritte", "anwenden", Z(
    "Für einen Handwerker gilt K = 45 + 38 · t: K sind die Kosten in €, 45 € kostet die Anfahrt, t ist die Arbeitszeit in Stunden. Die Rechnung beträgt 235 €. Wie viele Stunden hat er gearbeitet?",
    5, "(235 - 45) / 38", "190 / 38", "Erst die Anfahrt abziehen, dann durch den Preis je Stunde teilen.",
    "235 − 45 = 190, dann 190 : 38 = 5 Stunden. Probe: 45 + 38 · 5 = 235.",
    [B("235 / 38 - 45", "erst geteilt, dann die Anfahrt abgezogen", REIHE), B("(235 + 45) / 38", "die Anfahrt addiert statt abgezogen", GLEICH), B("235 - 45", "nach dem Abziehen nicht durch 38 geteilt")], einheit="h"), g="direkt", regel=GR)
neu(T, "zwei_schritte", "anwenden", Z(
    "In einem Fitnessstudio zahlt man einmal 30 € Aufnahmegebühr und dann 25 € für jeden Monat. Für die Kosten nach n Monaten gilt K = 30 + 25 · n (K in €). Lea hat bisher 280 € bezahlt. Wie viele Monate ist sie schon Mitglied?",
    10, "(280 - 30) / 25", "250 / 25", "Gehe rückwärts: Was kam zuletzt dazu?",
    "280 − 30 = 250, dann 250 : 25 = 10 Monate. Probe: 30 + 25 · 10 = 280.",
    [B("280 / 25", "die Aufnahmegebühr vergessen"), B("(280 + 30) / 25", "die Aufnahmegebühr addiert statt abgezogen", GLEICH), B("280 / 25 - 30", "erst geteilt, dann abgezogen", REIHE)], einheit="Monate"), g="einkleidung", regel=GR)
neu(T, "zwei_schritte", "umkehren", Z(
    "Eine Kerze ist anfangs 24 cm hoch und brennt jede Stunde gleichmäßig 1,5 cm ab. Für ihre Höhe gilt H = 24 − 1,5 · t: H in cm, t in Stunden. Nach wie vielen Stunden ist die Kerze noch 7,5 cm hoch?",
    11, "(24 - 7.5) / 1.5", "16.5 / 1.5", "Welcher Teil der Kerze ist abgebrannt? Teile ihn dann durch das, was in einer Stunde abbrennt.",
    "Abgebrannt sind 24 − 7,5 = 16,5 cm. 16,5 : 1,5 = 11 Stunden. Umgestellt: t = (24 − H) : 1,5. Probe: 24 − 1,5 · 11 = 7,5.",
    [B("7.5 / 1.5", "die Resthöhe statt des abgebrannten Teils durch 1,5 geteilt"), B("(24 + 7.5) / 1.5", "die Resthöhe addiert statt abgezogen", GLEICH), B("24 - 7.5", "nach dem Abziehen nicht durch 1,5 geteilt")], einheit="h"), g="umkehr", regel=GR)
neu(T, "zwei_schritte", "umkehren", L(
    "Ein Taxi berechnet eine Grundgebühr G und für jeden Kilometer den Preis p, also K = G + p · s (K in €, s in km). Eine Fahrt über 6 km kostet 16 €, eine Fahrt über 10 km kostet 24 €. Wie hoch ist der Preis p für einen Kilometer, und wie hoch ist die Grundgebühr G?",
    "p = □ €; G = □ €", [2, 4], ["(24 - 16) / (10 - 6)", "16 - 6 * {1}"], ["8 / 4", "24 - 20"],
    "Vergleiche die beiden Fahrten: Um wie viel sind Strecke und Preis größer? Danach rechnest du bei einer Fahrt rückwärts.",
    "Die längere Fahrt ist 4 km länger und kostet 8 € mehr, also p = 8 : 4 = 2 €. Bei 6 km: 16 = G + 2 · 6, also G = 16 − 12 = 4 €. Probe mit 10 km: 4 + 20 = 24.",
    {0: [(2.4, None, "den Preis der zweiten Fahrt durch ihre Strecke geteilt und die Grundgebühr übersehen", "24 / 10")],
     1: [(10, None, "die km-Zahl statt der Kosten für die km abgezogen: 16 − 6", "16 - 6"), (8, None, "den Mehrpreis der längeren Fahrt als Grundgebühr genommen", "24 - 16")]}), g="rueckwaerts", regel=GR)
neu(T, "zwei_schritte", "verfahren_waehlen", W(
    "Die Formel K = G + p · s soll nach s umgestellt werden. In welcher Reihenfolge geht man vor?",
    "Erst G abziehen, dann durch p teilen.",
    [("Erst durch p teilen, dann G abziehen.", "die Reihenfolge nicht umgekehrt; G kam zuletzt dazu und muss zuerst weg", REIHE),
     ("Erst G addieren, dann mit p malnehmen.", "dieselben Rechnungen wie in der Formel gemacht statt der Umkehrrechnungen", GLEICH),
     ("Erst mit p malnehmen, dann G abziehen.", "mal statt geteilt und die Reihenfolge nicht umgekehrt")],
    "Rückwärts: Was in der Formel zuletzt gerechnet wird, machst du zuerst rückgängig.",
    "In K = G + p · s wird s zuerst mit p malgenommen, zuletzt wird G addiert. Rückwärts: erst G abziehen (K − G = p · s), dann durch p teilen: s = (K − G) : p.",
    lambda: all((K - 4) / F(2) == s_ for s_ in (F(3), F(5)) for K in [4 + 2 * s_]) and any(K / F(2) - 4 != s_ for s_ in (F(3),) for K in [4 + 2 * s_])), g="mehrschritt", regel=GR)
neu(T, "zwei_schritte", "bruecke", Z(
    "In einem Kopierladen gilt K = G + p · n: K sind die Kosten in €, G eine Grundgebühr, p der Preis je Seite und n die Zahl der Seiten. Die Tabelle zeigt drei Aufträge. Wie hoch ist die Grundgebühr G?",
    1.5, "3.5 - 10 * (5.5 - 3.5) / (20 - 10)", "3.5 - 2", "Von 10 auf 20 Seiten steigen die Kosten um wie viel? Daraus folgt der Preis je Seite.",
    "Von 10 auf 20 Seiten steigen die Kosten um 2 €, also p = 2 : 10 = 0,20 € je Seite. 10 Seiten kosten 2 €; dazu kommt G: 3,50 − 2 = 1,50 €. Probe mit 30 Seiten: 1,50 + 6 = 7,50.",
    [B("3.5", "die Kosten des ersten Auftrags für die Grundgebühr gehalten"), B("(5.5 - 3.5) / (20 - 10)", "den Preis je Seite statt der Grundgebühr angegeben"), B("3.5 / 10", "die Kosten einfach durch die Seitenzahl geteilt")], einheit="€",
    grafik=TAB(["Seiten n", "Kosten K"], ["10", "3,50 €"], ["20", "5,50 €"], ["30", "7,50 €"])), g="darstellung", regel=GR)
neu(T, "zwei_schritte", "fehler_detektiv", FD(
    "Für ein Taxi gilt K = 4 + 2 · s (K in €, s in km). Jule hat 20 € bezahlt und rechnet die Strecke aus:",
    [("Erst teile ich durch 2: 20 : 2 = 10.", False, True),
     ("Dann ziehe ich die Grundgebühr ab: 10 − 4 = 6.", True, 10 - 4 == 6),
     ("Also bin ich 6 km gefahren.", True, True)],
    "Was kam in der Formel zuletzt dazu? Das muss zuerst weg.",
    "Die Grundgebühr wurde in der Formel zuletzt addiert, also muss sie zuerst abgezogen werden. Zeile 1 nimmt die Schritte in der falschen Reihenfolge zurück. Richtig: 20 − 4 = 16 und 16 : 2 = 8 km. Probe: 4 + 2 · 8 = 20."), regel=GR)

# ───────── pruefen ─────────
neu(T, "pruefen", "lueckenweg", L(
    "Für ein Quadrat mit der Seitenlänge a gilt u = 4 · a (u ist der Umfang). Ole prüft die Umstellung a = u − 4. Er erfindet a = 7 cm. Dann ist u = 4 · 7 = ① cm. Die Umstellung liefert ① − 4 = ② cm. Weil das nicht die erfundene Seitenlänge ist, ist die Umstellung falsch.",
    "① = □; ② = □", [28, 24], ["4 * 7", "{1} - 4"], ["28", "24"],
    "Rechne zuerst mit der Formel u aus, dann setze u in die Umstellung ein.",
    "u = 4 · 7 = 28 cm. Die Umstellung liefert 28 − 4 = 24 cm statt 7 cm. Also ist a = u − 4 falsch. Richtig ist a = u : 4, denn 28 : 4 = 7.",
    {0: [(11, None, "4 + 7 statt 4 · 7 gerechnet", "4 + 7")], 1: [(7, None, "die richtige Umstellung u : 4 benutzt statt der zu prüfenden", "{1} / 4"), (32, None, "4 addiert statt abgezogen", "{1} + 4")]}),
    regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "anwenden", Z(
    "Für einen Quader gilt V = G · h: G ist die Grundfläche, h die Höhe. Für eine Probe erfindet Pia G = 7,5 und h = 4. Welchen Wert hat V?",
    30, "7.5 * 4", "75 * 4 / 10", "Setze die erfundenen Zahlen in die ursprüngliche Formel ein.",
    "V = 7,5 · 4 = 30. Mit diesem V kann Pia nun eine Umstellung prüfen, zum Beispiel h = V : G = 30 : 7,5 = 4.",
    [B("7.5 + 4", "addiert statt malgenommen"), B("7.5 / 4", "geteilt statt malgenommen")]), g="direkt", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "anwenden", Z(
    "Für einen Handytarif gilt K = 9 + 0,1 · m: K sind die Kosten in €, m die telefonierten Minuten. Ben stellt nach m um und erhält m = K : 0,1 − 9. Er macht die Probe mit m = 50. Welchen Wert liefert seine Umstellung?",
    131, "(9 + 0.1 * 50) / 0.1 - 9", "140 - 9", "Rechne zuerst K für 50 Minuten aus und setze dann K in Bens Umstellung ein.",
    "K = 9 + 0,1 · 50 = 9 + 5 = 14 €. Bens Umstellung: 14 : 0,1 − 9 = 140 − 9 = 131. Das ist nicht 50, also ist die Umstellung falsch. Richtig: m = (K − 9) : 0,1 = 5 : 0,1 = 50.",
    [B("50", "geglaubt, die Probe müsse 50 ergeben, ohne Bens Umstellung zu rechnen"), B("(9 + 0.1 * 50) / 0.1", "die − 9 in Bens Umstellung vergessen"), B("(9 + 0.1 * 50) * 0.1 - 9", "durch 0,1 teilen mit mal 0,1 verwechselt")]), g="einkleidung", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "umkehren", Z(
    "Fünf gleiche Kugeln kosten zusammen P Euro, eine Kugel kostet n Euro: P = 5 · n. Ein Kind stellt falsch um und schreibt n = P − 8. Für genau einen Preis n passt eine Probe trotzdem. Für welchen?",
    2, "8 / 4", int(next(F(k, 2) for k in range(1, 200) if 5 * F(k, 2) - 8 == F(k, 2))), "Setze P = 5 · n in die falsche Umstellung ein. Wann kommt wieder n heraus?",
    "Zu n gehört P = 5 · n. Die falsche Umstellung liefert 5 · n − 8. Das ist n, wenn 4 · n = 8, also n = 2 €. Probe: P = 10 und 10 − 8 = 2. Mit n = 3 gäbe es 15 − 8 = 7: ein Beispiel, das passt, beweist nichts.",
    [B("8", "die 8 aus der falschen Umstellung genommen"), B("5 * 2", "den Gesamtpreis P statt des Preises einer Kugel angegeben")], einheit="€"), g="umkehr", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "umkehren", Z(
    "Für ein Taxi gilt K = 3,5 + 2,5 · s (K in €, s in km). Pia stellt um und schreibt s = (K − 2,5) : 3,5; sie hat die beiden Zahlen vertauscht. Für genau eine Strecke s passt eine Probe trotzdem. Für welche?",
    1, "1", int(next(s_ for s_ in [F(k, 4) for k in range(1, 200)] if (F(7, 2) + F(5, 2) * s_ - F(5, 2)) / F(7, 2) == s_)), "Setze K = 3,5 + 2,5 · s in Pias Umstellung ein und überlege, wann wieder s herauskommt.",
    "Pias Umstellung liefert (3,5 + 2,5 · s − 2,5) : 3,5 = (1 + 2,5 · s) : 3,5. Das ist s, wenn 1 + 2,5 · s = 3,5 · s, also s = 1. Genau darum soll man für die Probe keine 1 nehmen. "
    "Mit s = 3 (K = 11) liefert Pia 8,5 : 3,5, das ist nicht 3. Richtig ist s = (K − 3,5) : 2,5.",
    [B("0", "die 0 vermutet; mit s = 0 ist K = 3,5, und Pias Umstellung liefert keine 0"), B("3.5", "die Grundgebühr 3,5 genommen"), B("2.5", "den Preis je km genommen")], einheit="km"), g="rueckwaerts", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "verfahren_waehlen", W(
    f"{OBST} Mia hat falsch nach m umgestellt: m = k : P. Sie macht die Probe mit vier Zahlenpaaren. Bei welchem Paar passt ihre falsche Umstellung zufällig?",
    "k = 4 und m = 1",
    [("k = 2 und m = 4", "mit k = 2 und m = 4 ist P = 8, und k : P = 0,25 ist nicht 4; die Probe zeigt den Fehler"),
     ("k = 3 und m = 3", "mit k = 3 und m = 3 ist P = 9, und k : P ist ein Drittel, nicht 3; die Probe zeigt den Fehler"),
     ("k = 5 und m = 2", "mit k = 5 und m = 2 ist P = 10, und k : P = 0,5 ist nicht 2; die Probe zeigt den Fehler")],
    "Rechne für jedes Paar zuerst P = k · m aus und setze dann in Mias Umstellung ein.",
    "Mit k = 4 und m = 1 ist P = 4, und Mias Umstellung liefert 4 : 4 = 1 – zufällig richtig. Bei m = 1 sind P und k gleich. Darum nimmt man für die Probe keine 1. "
    "Bei den anderen Paaren zeigt die Probe den Fehler: P = 8 und 2 : 8 = 0,25; P = 9 und 3 : 9 ist ein Drittel; P = 10 und 5 : 10 = 0,5. Richtig ist m = P : k.",
    lambda: F(4, 4 * 1) == 1 and all(F(k_, k_ * m_) != m_ for k_, m_ in ((2, 4), (3, 3), (5, 2)))), g="mehrschritt", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "zwei_wege", Z(
    "Für ein gleichseitiges Dreieck mit der Seitenlänge a gilt u = 3 · a (u ist der Umfang). Ali stellt nach a um und schreibt a = u : 3. Bea schreibt a = u · 1/3. Beide Umstellungen sind richtig. Berechne a für u = 45 cm mit Beas Umstellung.",
    15, "45 * 1 / 3", "45 / 3", "Ein Drittel von etwas nehmen ist dasselbe wie durch 3 teilen.",
    "Bea: 45 · 1/3 = 15 cm. Ali: 45 : 3 = 15 cm. Beide Umstellungen geben dasselbe. Probe: 3 · 15 = 45.",
    [B("45 * 3", "mit 3 malgenommen statt mit einem Drittel", GLEICH), B("45 - 3", "mal mit minus rückgängig gemacht")], einheit="cm"), g="mehrschritt", regel=GR, zweifel=Z_PROBE)
neu(T, "pruefen", "fehler_detektiv", FD(
    "Für ein Quadrat gilt u = 4 · a (u ist der Umfang, a die Seitenlänge). Dana prüft die Umstellung a = u : 4:",
    [("Ich erfinde a = 6 cm.", True, True),
     ("Dann ist u = 4 · 6 = 24 cm.", True, F(4) * 6 == 24),
     ("In die Umstellung: 24 : 4 = 8 cm.", False, True),
     ("8 cm ist nicht 6 cm, also ist die Umstellung falsch.", True, True)],
    "Rechne jede Zeile mit den Zahlen nach.",
    "Zeile 1 und 2 stimmen. In Zeile 3 hat Dana falsch geteilt: 24 : 4 = 6. Dann liefert die Umstellung wieder 6 cm, sie ist richtig. Zeile 4 folgt nur aus dem Rechenfehler."), regel=GR, zweifel=Z_PROBE)

# ───────── einsetzen ─────────
neu(T, "einsetzen", "lueckenweg", L(
    "Für eine Fahrt mit gleichbleibender Geschwindigkeit gilt v = s : t (v Geschwindigkeit, s Strecke, t Zeit). Gesucht ist die Zeit für 60 km mit 15 km/h. Mal t und durch v teilen gibt t = s : v = ① h. Das sind ② Minuten.",
    "① = □; ② = □", [4, 240], ["60 / 15", "{1} * 60"], ["4", "240"],
    "Erst umstellen, dann einsetzen. Eine Stunde hat 60 Minuten.",
    "t = s : v = 60 km : 15 km/h = 4 h. km geteilt durch km/h ergibt h. 4 h = 4 · 60 = 240 Minuten.",
    {0: [(900, GLEICH, "s mit v malgenommen statt geteilt", "60 * 15"), (0.25, None, "v durch s geteilt statt s durch v", "15 / 60")],
     1: [(24, None, "nur mit 6 statt mit 60 malgenommen", "{1} * 6"), (64, None, "60 addiert statt malgenommen", "{1} + 60")]}), regel=GR)
neu(T, "einsetzen", "anwenden", Z(
    "Ein Auto fährt 3,5 h lang mit gleichbleibend 90 km/h. Für die Strecke gilt s = v · t. Wie viele Kilometer fährt es?",
    315, "90 * 3.5", "90 * 3.5", "Setze v und t mit ihren Einheiten ein: km/h mal h ergibt km.",
    "s = v · t = 90 km/h · 3,5 h = 315 km.",
    [B("90 / 3.5", "geteilt statt malgenommen"), B("90 + 3.5", "addiert statt malgenommen")], einheit="km"), g="direkt", regel=GR)
neu(T, "einsetzen", "anwenden", Z(
    "Ein Radfahrer fährt mit gleichbleibend 16 km/h. Wie viele Minuten braucht er für 28 km? Benutze v = s : t.",
    105, "28 / 16 * 60", "1.75 * 60", "Stelle zuerst nach t um. Das Ergebnis ist in Stunden; rechne dann in Minuten um.",
    "t = s : v = 28 : 16 = 1,75 h. 1,75 · 60 = 105 Minuten. Probe: 16 km/h · 1,75 h = 28 km.",
    [B("28 / 16", "die Zeit in Stunden statt in Minuten angegeben"), B("28 * 16", "s mit v malgenommen", GLEICH), B("28 / 16 * 100", "1 h als 100 Minuten gerechnet")], einheit="min"), g="einkleidung", regel=GR)
neu(T, "einsetzen", "umkehren", Z(
    "Für den Preis von Käse gilt P = k · m: P Preis in €, k Preis für 1 kg in €, m Menge in kg. 2,5 kg kosten 9 €. Was kosten 4 kg desselben Käses?",
    14.4, "9 / 2.5 * 4", "3.6 * 4", "Bestimme zuerst k aus den ersten Angaben, dann setze k und die neue Menge ein.",
    "k = P : m = 9 : 2,5 = 3,60 € für 1 kg. Dann P = 3,60 · 4 = 14,40 €. Probe: 3,60 · 2,5 = 9.",
    [B("9 * 2.5 * 4", "k = P · m gerechnet statt P : m", GLEICH), B("9 + 4 - 2.5", "den Unterschied der Mengen dazugezählt statt mit dem Preis für 1 kg zu rechnen"), B("9 / 4 * 2.5", "Menge und Preis vertauscht")], einheit="€"), g="umkehr", regel=GR)
neu(T, "einsetzen", "umkehren", L(
    "Eine Läuferin läuft mit gleichbleibendem Tempo 10 km in 50 Minuten. Wie schnell ist sie in km/h? Und wie viele Minuten bräuchte sie bei diesem Tempo für 21 km?",
    "v = □ km/h; Zeit für 21 km: □ Minuten", [12, 105], ["10 / (50 / 60)", "21 / {1} * 60"], ["600 / 50", "21 * 5"],
    "50 Minuten sind 50/60 Stunden. Danach stellst du v = s : t nach t um.",
    "50 min = 5/6 h. v = s : t = 10 : 5/6 = 12 km/h. Für 21 km: t = s : v = 21 : 12 = 1,75 h = 105 Minuten. Kürzer: Für 1 km braucht sie 5 Minuten, also 21 · 5 = 105.",
    {0: [(0.2, None, "km durch Minuten geteilt und nicht in Stunden umgerechnet", "10 / 50"), (5, None, "Minuten je km statt km je Stunde angegeben", "50 / 10")],
     1: [(1.75, None, "die Zeit in Stunden statt in Minuten angegeben", "21 / {1}"), (252, GLEICH, "s mit v malgenommen statt geteilt", "21 * {1}")]}), g="rueckwaerts", regel=GR)
neu(T, "einsetzen", "verfahren_waehlen", W(
    "Gesucht ist die Zeit für 45 km bei 18 km/h. Welche Rechnung ergibt eine Zeit?",
    "45 km : 18 km/h",
    [("18 km/h : 45 km", "v durch s geteilt; die Einheit ist dann keine Zeit"), ("45 km · 18 km/h", "s mit v malgenommen; die Einheit ist dann keine Zeit", GLEICH),
     ("45 km − 18 km/h", "Strecke und Geschwindigkeit kann man nicht voneinander abziehen")],
    "km geteilt durch km/h ergibt h.",
    "Aus v = s : t folgt t = s : v. 45 km : 18 km/h = 2,5 h, denn km geteilt durch km/h ergibt h. Die Einheit zeigt, ob die Umstellung stimmt.",
    lambda: F(45, 18) == F(5, 2) and F(18, 45) != F(5, 2)), g="mehrschritt", regel=GR)
neu(T, "einsetzen", "bruecke", Z(
    "Die Tabelle zeigt Zeit und Strecke eines Zuges, der mit gleichbleibender Geschwindigkeit fährt. Wie viele Stunden braucht der Zug für 405 km?",
    4.5, "405 / (180 / 2)", "405 / 90", "Bestimme zuerst die Geschwindigkeit aus der Tabelle, dann stelle v = s : t nach t um.",
    "v = s : t = 180 km : 2 h = 90 km/h (auch 270 : 3 = 90). Für 405 km: t = s : v = 405 : 90 = 4,5 h. Probe: 90 · 4,5 = 405.",
    [B("405 / 180", "die Strecke aus der ersten Zeile als Geschwindigkeit genommen"), B("405 * 90 / 100", "mit v malgenommen und durch 100 geteilt"), B("90 / 405", "v durch s geteilt")], einheit="h",
    grafik=TAB(["Zeit t", "Strecke s"], ["2 h", "180 km"], ["3 h", "270 km"])), g="darstellung", regel=GR)
neu(T, "einsetzen", "fehler_detektiv", FD(
    "Finn will wissen, wie lange er für 36 km mit 24 km/h braucht:",
    [("Aus v = s : t folgt t = v : s.", False, True),
     ("Also t = 24 : 36 = 2/3 h.", True, F(24, 36) == F(2, 3)),
     ("Das sind 40 Minuten.", True, F(2, 3) * 60 == 40)],
    "Prüfe mit den Einheiten: Was ergibt km/h geteilt durch km?",
    "Zeile 1 ist falsch: Aus v = s : t folgt t = s : v. Richtig: t = 36 : 24 = 1,5 h = 90 Minuten. Mit Einheiten: km/h geteilt durch km ist keine Zeit. Zeile 2 und 3 rechnen mit der falschen Umstellung richtig weiter."), regel=GR)

# ───────── geometrie ─────────
neu(T, "geometrie", "lueckenweg", L(
    "Ein Dreieck hat den Flächeninhalt A = 35 cm² und die Grundseite g = 10 cm. Gesucht ist die Höhe h in A = g · h : 2. Erst „: 2“ rückgängig machen: 2 · 35 = ①. Dann durch g teilen: h = ① : 10 = ② cm.",
    "① = □; ② = □", [70, 7], ["2 * 35", "{1} / 10"], ["70", "7"],
    "Rückwärts: zuerst das „: 2“, dann das „· g“ rückgängig machen.",
    "2 · 35 = 70 = g · h. Dann h = 70 : 10 = 7 cm. Probe: 10 · 7 : 2 = 35.",
    {0: [(17.5, GLEICH, "durch 2 geteilt statt mit 2 malgenommen", "35 / 2")], 1: [(700, None, "mit 10 malgenommen statt geteilt", "{1} * 10")]}), regel=RE)
neu(T, "geometrie", "anwenden", Z(
    "Ein rechteckiger Garten hat den Flächeninhalt 91 m² und ist 13 m lang. Für das Rechteck gilt A = a · b. Wie breit ist der Garten?",
    7, "91 / 13", "91 / 13", "Stelle A = a · b nach b um.",
    "b = A : a = 91 : 13 = 7 m. Probe: 13 · 7 = 91.",
    [B("91 - 13", "mal mit minus rückgängig gemacht"), B("91 / 13 / 2", "wie beim Dreieck halbiert, obwohl es ein Rechteck ist")], einheit="m"), g="direkt", regel=GR)
neu(T, "geometrie", "anwenden", Z(
    "Ein dreieckiger Wimpel braucht 600 cm² Stoff. Seine Spitze ist 40 cm von der oberen Kante entfernt; diese Kante ist die Grundseite, und 40 cm ist die Höhe. Wie lang ist die obere Kante?",
    30, "2 * 600 / 40", "1200 / 40", "In A = g · h : 2 ist jetzt g gesucht. Mach die Rechnungen rückwärts rückgängig.",
    "2 · 600 = 1200 = g · 40. g = 1200 : 40 = 30 cm. Probe: 30 · 40 : 2 = 600.",
    [B("600 / 40", "das „: 2“ der Flächenformel vergessen", HALB), B("600 / 40 / 2", "durch 2 geteilt statt mit 2 malgenommen")], einheit="cm"), g="einkleidung", regel=RE)
neu(T, "geometrie", "umkehren", Z(
    "Zur Erinnerung: Für einen Quader mit Länge a, Breite b und Höhe c gilt V = a · b · c. Ein quaderförmiger Sandkasten fasst 84 m³ Sand, er ist 7 m lang und 4 m breit. Wie tief ist er?",
    3, "84 / (7 * 4)", "84 / 28", "Teile V durch das Produkt der beiden bekannten Maße.",
    "c = V : (a · b) = 84 : 28 = 3 m. Probe: 7 · 4 · 3 = 84.",
    [B("84 / 7 * 4", "ohne Klammer gerechnet: erst durch 7, dann mal 4"), B("84 - 7 - 4", "mal mit minus rückgängig gemacht")], einheit="m"), g="umkehr", regel=GR)
neu(T, "geometrie", "umkehren", L(
    "Ein Dreieck und ein Rechteck haben denselben Flächeninhalt. Das Rechteck ist 9 cm lang und 4 cm breit. Das Dreieck hat eine 12 cm lange Grundseite. Wie groß ist der Flächeninhalt, und wie lang ist die Höhe des Dreiecks auf dieser Grundseite?",
    "A = □ cm²; h = □ cm", [36, 6], ["9 * 4", "2 * {1} / 12"], ["36", "72 / 12"],
    "Rechne zuerst die Fläche des Rechtecks aus. Dann stelle die Flächenformel des Dreiecks nach h um.",
    "A = 9 · 4 = 36 cm². Für das Dreieck: 36 = 12 · h : 2, also 72 = 12 · h und h = 6 cm. Probe: 12 · 6 : 2 = 36.",
    {0: [(26, None, "den Umfang des Rechtecks statt des Flächeninhalts berechnet", "2 * 9 + 2 * 4")],
     1: [(3, HALB, "das „: 2“ der Flächenformel vergessen: 36 : 12", "{1} / 12"), (1.5, None, "durch 2 geteilt statt mit 2 malgenommen", "{1} / 12 / 2")]}), g="rueckwaerts", regel=RE)
neu(T, "geometrie", "verfahren_waehlen", W(
    "Mit welcher Formel berechnet man die Höhe h eines Dreiecks aus dem Flächeninhalt A und der Grundseite g?",
    "h = 2 · A : g",
    [("h = A : g", "das „: 2“ der Flächenformel vergessen", HALB), ("h = A : (2 · g)", "durch 2 geteilt statt mit 2 malgenommen"), ("h = 2 · g : A", "A und g vertauscht")],
    "Aus A = g · h : 2: erst das „: 2“ rückgängig machen, dann durch g teilen.",
    "A = g · h : 2. Mal 2: 2 · A = g · h. Durch g: h = 2 · A : g. Probe mit g = 6, h = 4: A = 12, und 2 · 12 : 6 = 4.",
    lambda: F(2 * 12, 6) == 4 and F(12, 6) != 4 and F(12, 12) != 4 and F(12, 12) != 4 and F(2 * 6, 12) != 4), g="mehrschritt", regel=RE)
neu(T, "geometrie", "zwei_wege", Z(
    "Ein Dreieck hat den Flächeninhalt 63 cm² und die Grundseite 14 cm. Kai rechnet erst 2 · 63 und teilt dann durch 14. Nele teilt erst 63 durch 14 und nimmt dann mit 2 mal. Wie lang ist die Höhe?",
    9, "2 * 63 / 14", "63 / 14 * 2", "Beide Wege machen dieselben zwei Rechnungen rückgängig, nur in anderer Reihenfolge.",
    "Kai: 2 · 63 = 126, 126 : 14 = 9 cm. Nele: 63 : 14 = 4,5, 4,5 · 2 = 9 cm. Bei Mal und Geteilt darf man hier die Reihenfolge tauschen. Probe: 14 · 9 : 2 = 63.",
    [B("63 / 14", "das „: 2“ der Flächenformel vergessen", HALB), B("63 / 14 / 2", "durch 2 geteilt statt mit 2 malgenommen")], einheit="cm"), g="mehrschritt", regel=RE)
neu(T, "geometrie", "fehler_detektiv", FD(
    "Greta berechnet die Grundseite eines Dreiecks mit A = 24 cm² und h = 6 cm:",
    [("Für das Dreieck gilt A = g · h : 2.", True, True),
     ("Also ist g = A : h = 24 : 6.", False, True),
     ("Damit ist g = 4 cm.", True, F(24, 6) == 4)],
    "Was passiert mit dem „: 2“ der Formel beim Umstellen?",
    "Zeile 1 stimmt. In Zeile 2 fehlt das Rückgängigmachen von „: 2“. Richtig: g = 2 · A : h = 48 : 6 = 8 cm. Probe: 8 · 6 : 2 = 24. Zeile 3 rechnet mit dem Fehler richtig weiter."), regel=RE)
