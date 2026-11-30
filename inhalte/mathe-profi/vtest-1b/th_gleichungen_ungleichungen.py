T = "gleichungen.ungleichungen"
LP = "M8 2 Lineare Funktionen (lineare Ungleichungen rechnerisch lösen, Intervallschreibweise)"
# Welle 3, Kind 2 (Klasse 8). Lernziele umdrehen, intervall, pruefen, sachaufgabe (Muster RVRVVRV: kein RR, kein VVV; grafisch braucht ein Bild und bleibt R).
# Je Lernziel 1 Test + 2 Korrektur + 2 Sicherung, Feld schema. Wortlisten, Blindlösung, Tabelle: bericht-welle3-gleichungen.ungleichungen.md.


def _erfuellt(lhs, op, rhs, x):
    l_, r_ = eval(lhs, {"F": F}, {"x": F(x)}), eval(rhs, {"F": F}, {"x": F(x)})
    return {"<": l_ < r_, ">": l_ > r_, "<=": l_ <= r_, ">=": l_ >= r_}[op]


def _ganz(lhs, op, rhs, von=-30, bis=30):
    return [x for x in range(von, bis + 1) if _erfuellt(lhs, op, rhs, x)]


REGEL[(T, "umdrehen")] = "rr.waage"
REGEL[(T, "intervall")] = REGEL[(T, "pruefen")] = REGEL[(T, "sachaufgabe")] = "id.algebra.gleichung_loesen"
ABG[(T, "umdrehen")] = "Die Übungen lösen eine Ungleichung mit negativem Faktor; hier wird aus der Lösung auf den Faktor zurückgeschlossen, ein fehlendes Umdrehen in einer Rechnung gefunden und eine falsche Begründung für das Umdrehen beurteilt."
ABG[(T, "intervall")] = "Die Übungen geben eine Lösungsmenge als Intervall an; hier wird aus dem Intervall auf eine Zahl der Ungleichung zurückgeschlossen, die Grenze über die kleinste ganze Lösung geprüft und eine Ungleichung mit Parameter so gewählt, dass eine bestimmte Zahl die größte Lösung ist."
ABG[(T, "pruefen")] = "Die Übungen prüfen eine Lösung durch Einsetzen; hier zeigt eine Probe, dass eine Rechnung falsch ist, eine Sachrechnung wird an der Grenze geprüft und beurteilt, was eine einzelne Probe weit weg von der Grenze zeigt."
ABG[(T, "sachaufgabe")] = "Die Übungen übersetzen „höchstens“ und runden ab; hier wird zwischen Ab- und Aufrunden entschieden („mehr als“, „mindestens“), ein Tarifvergleich mit „billiger“ gelöst und rückwärts eine Höchstmasse bestimmt."

# ───────── umdrehen ─────────
neu(T, "umdrehen", "test", "parameter", L(
    "In der Ungleichung a · x < 12 ist a eine feste Zahl ungleich 0. Löst man sie nach x auf, erhält man x > −4. Welche Zahl ist a? "
    "Und wie viele ganze Zahlen von −6 bis 6 (einschließlich) erfüllen die Ungleichung?",
    "a = □; Anzahl: □", [-3, 10], ["12 / -4", "6 - (-4)"],
    [next(a for a in range(-20, 21) if a != 0 and all(_erfuellt(f"F({a})*x", "<", "F(12)", F(k, 20)) == (F(k, 20) > -4) for k in range(-400, 401))),
     len(_ganz("F(-3)*x", "<", "F(12)", -6, 6))],
    "Aus a · x < 12 wird beim Teilen durch a entweder x < 12 : a (a positiv) oder, mit umgedrehtem Zeichen, x > 12 : a (a negativ). Da „>“ herauskommt, ist a negativ, und 12 : a = −4 gibt a = −3. "
    "Lösung x > −4: Von −6 bis 6 sind das −3, −2, …, 6, also 10 ganze Zahlen; die −4 selbst gehört nicht dazu. Ohne Umdrehen (x < −4) wären es nur −6 und −5.",
    {0: [(3, "das Vorzeichen übersehen: 12 : 4", "12 / 4"), (-48, "malgenommen statt geteilt: 12 · (−4)", "12 * -4")],
     1: [(2, "die Lösung ohne Umdrehen als x < −4 gelesen und −6 und −5 gezählt", "2"), (11, "die Grenze −4 mitgezählt", "6 - (-4) + 1")]}),
    lp=LP, idee="faktor_aus_loesung", schema=False)
neu(T, "umdrehen", "korrektur", "umkehr", Z(
    "In der Ungleichung −7x ≥ b ist b eine feste Zahl. Die Ungleichung hat die Lösung x ≤ 2,5. Welche Zahl ist b?",
    -17.5, "-7 * 2.5", next(F(b, 2) for b in range(-120, 121) if all(_erfuellt("F(-7)*x", ">=", f"F({b}, 2)", F(k, 20)) == (F(k, 20) <= F(5, 2)) for k in range(-400, 401))),
    "Teilen durch −7 dreht das Zeichen um: x ≤ b : (−7). Das soll x ≤ 2,5 sein, also b : (−7) = 2,5 und b = −17,5. Probe: x = 2,5 gibt −17,5 ≥ −17,5, x = 3 gibt −21 ≥ −17,5, das ist falsch.",
    [B("7 * 2.5", "das Minus vor der 7 übersehen"), B("-2.5", "die Grenze 2,5 mit Minus als b genommen")]),
    form="umkehren", lp=LP, idee="zahl_aus_loesung", schema=False)
neu(T, "umdrehen", "korrektur", "mehrschritt", L(
    "Ole löst 7 − 2x < 15. Zeile 1: Auf beiden Seiten 7 abziehen: −2x < 8. Zeile 2: Durch −2 teilen: x < −4. Zeile 3: Also ist zum Beispiel −5 eine Lösung. "
    "In welcher Zeile steckt der erste Fehler, und welche ist die kleinste ganze Zahl, die die Ungleichung erfüllt?",
    "Fehler in Zeile □; kleinste ganze Lösung: □", [2, -3], ["2", "-4 + 1"], [2, min(_ganz("7 - 2*x", "<", "F(15)"))],
    "Zeile 1 stimmt. In Zeile 2 wird durch die negative Zahl −2 geteilt, dabei muss das Zeichen umgedreht werden: x > −4. Die −4 gehört nicht dazu, die kleinste ganze Lösung ist −3. "
    "Probe: 7 − 2 · (−3) = 13 < 15 stimmt; Oles −5 gibt 17 < 15, das ist falsch.",
    {0: [(1, "das Abziehen in Zeile 1 für falsch gehalten; es ist richtig", "1"), (3, "erst den Schluss in Zeile 3 für falsch gehalten", "3")],
     1: [(-4, "die Grenze −4 mitgezählt", "-4"), (-5, "Oles Zahl übernommen", "-5")]}),
    form="fehler_detektiv", lp=LP, idee="fehlendes_umdrehen", schema=False)
neu(T, "umdrehen", "sicherung", "begruenden", W(
    "Mia löst −4x > 8 und dreht dabei das Zeichen um: x < −2. Welche Begründung für das Umdrehen ist richtig?",
    "Umgedreht wird, weil beide Seiten durch die Zahl −4 geteilt werden.",
    [("Umgedreht wird, weil rechts eine positive Zahl steht.", "geglaubt, die Zahl rechts entscheide; bei −4x > −8 wird ebenso umgedreht, bei 4x > 8 nicht"),
     ("Umgedreht wird, weil links ein x steht und rechts nur eine Zahl.", "geglaubt, die Form der Seiten entscheide; bei 4x > 8 steht auch links ein x, und es wird nicht umgedreht"),
     ("Umgedreht wird, weil aus > beim Lösen einer Ungleichung immer < wird.", "geglaubt, man drehe immer um; bei 4x > 8 bleibt es bei x > 2")],
    "Man teilt beide Seiten durch −4. Teilen durch eine negative Zahl dreht die Reihenfolge um: Aus 2 < 3 wird −2 > −3. Darum wird aus > hier <: x < −2. "
    "Probe: −3 gibt 12 > 8, stimmt; −1 gibt 4 > 8, falsch. Bei 4x > 8 wird nicht umgedreht (x > 2), auch bei −4x > −8 wird umgedreht (x < 2).",
    lambda: (_ganz("F(-4)*x", ">", "F(8)", -10, 10) == list(range(-10, -2))) and _ganz("4*x", ">", "F(8)", -10, 10) == list(range(3, 11)) and _ganz("F(-4)*x", ">", "F(-8)", -10, 10) == list(range(-10, 2)), pos=2),
    lp=LP, idee="grund_fuers_umdrehen", schema=False)
neu(T, "umdrehen", "sicherung", "mehrschritt", Z(
    "Löse −6x + 5 ≥ 29. Die Lösung hat die Form x ≤ □. Welche Zahl gehört in das Kästchen?",
    -4, "(29 - 5) / -6", max(_ganz("F(-6)*x + 5", ">=", "F(29)")),
    "5 abziehen: −6x ≥ 24. Durch −6 teilen und umdrehen: x ≤ −4. Probe: x = −4 gibt 29 ≥ 29, stimmt; x = −3 gibt 23 ≥ 29, falsch.",
    [B("24 / 6", "das Minus vor der 6 übersehen"), B("29 - 5", "nach dem Abziehen nicht durch −6 geteilt")]),
    lp=LP, idee="umdrehen_rechnen", schema=True)

# ───────── intervall ─────────
neu(T, "intervall", "test", "transfer", L(
    "Die Lösungsmenge der Ungleichung 3 − 2x < 11 ist ein Intervall. Gib seine Grenze an und die kleinste ganze Zahl, die zum Intervall gehört.",
    "Grenze: □; kleinste ganze Zahl: □", [-4, -3], ["(11 - 3) / -2", "-4 + 1"], [-4, min(_ganz("3 - 2*x", "<", "F(11)"))],
    "3 abziehen: −2x < 8. Durch −2 teilen und umdrehen: x > −4. Das Intervall ist ]−4; ∞[; die Klammer zeigt von der −4 weg, die Grenze gehört nicht dazu. Die kleinste ganze Zahl darin ist −3.",
    {0: [(4, "nicht auf das Minus vor 2x geachtet", "(11 - 3) / 2"), (-7, "die 3 addiert statt abgezogen", "(11 + 3) / -2")],
     1: [(-4, "die Grenze mitgezählt; bei „>“ gehört sie nicht dazu", "-4"), (5, "ohne Umdrehen und mit falschem Vorzeichen gerechnet", "4 + 1")]}),
    lp=LP, idee="grenze_und_kleinste", schema=False)
neu(T, "intervall", "korrektur", "umkehr", Z(
    "In der Ungleichung 5x + c ≥ 2 ist c eine feste Zahl. Die Lösungsmenge ist das Intervall [3; ∞[. Welche Zahl ist c?",
    -13, "2 - 5 * 3", next(c for c in range(-50, 51) if all(_erfuellt(f"5*x + {c}", ">=", "F(2)", F(k, 20)) == (F(k, 20) >= 3) for k in range(-400, 401))),
    "An der Grenze 3 sind beide Seiten gleich: 5 · 3 + c = 2, also c = 2 − 15 = −13. Probe: 5x − 13 ≥ 2 gibt 5x ≥ 15 und x ≥ 3, das ist [3; ∞[.",
    [B("5 * 3 - 2", "das Vorzeichen vertauscht: 15 − 2"), B("2 + 5 * 3", "15 addiert statt abgezogen")]),
    form="umkehren", lp=LP, idee="zahl_aus_intervall", schema=False)
neu(T, "intervall", "korrektur", "darstellung", Z(
    "Wie viele ganze Zahlen von −12 bis 0 (einschließlich) liegen in der Lösungsmenge der Ungleichung −3x ≥ 21?",
    6, "-7 - (-12) + 1", len(_ganz("F(-3)*x", ">=", "F(21)", -12, 0)),
    "Durch −3 teilen und umdrehen: x ≤ −7. Das Intervall ist ]−∞; −7], die −7 gehört dazu. Von −12 bis 0 sind das −12, −11, −10, −9, −8, −7, also 6 Zahlen.",
    [B("0 - (-7) + 1", "nicht umgedreht und x ≥ −7 gezählt: −7 bis 0"), B("-7 - (-12)", "die Grenze −7 nicht mitgezählt")], einheit="Zahlen"),
    lp=LP, idee="zaehlen_im_intervall", schema=False)
neu(T, "intervall", "sicherung", "parameter", L(
    "In der Ungleichung 2x < k ist k eine ganze Zahl. Die größte ganze Zahl in der Lösungsmenge soll 7 sein. Welches ist die kleinste mögliche Zahl k, und welches die größte?",
    "kleinstes k = □; größtes k = □", [15, 16], ["2 * 7 + 1", "2 * 8"],
    [min(k for k in range(0, 40) if max(_ganz("2*x", "<", f"F({k})")) == 7), max(k for k in range(0, 40) if max(_ganz("2*x", "<", f"F({k})")) == 7)],
    "Die Lösung ist x < k : 2. Damit 7 dazugehört, muss 7 < k : 2 sein, also k > 14. Damit 8 nicht dazugehört, darf k : 2 höchstens 8 sein, also k ≤ 16. Ganze k: 15 und 16. "
    "Probe: k = 15 gibt x < 7,5, k = 16 gibt x < 8; in beiden Fällen ist 7 die größte ganze Lösung. Mit k = 17 wäre x < 8,5, und 8 gehörte dazu.",
    {0: [(14, "k = 14 genommen; dann ist x < 7, und 7 gehört nicht dazu", "2 * 7")],
     1: [(17, "k = 17 genommen; dann ist x < 8,5, und 8 gehört dazu", "2 * 8 + 1")]}),
    lp=LP, idee="parameter_groesste_loesung", schema=False)
neu(T, "intervall", "sicherung", "mehrschritt", Z(
    "Die Lösungsmenge der Ungleichung 2(x − 3) < 5x + 9 ist ein Intervall der Form ]□; ∞[. Welche Zahl gehört in das Kästchen?",
    -5, "(9 + 6) / -3", min(_ganz("2*(x - 3)", "<", "5*x + 9")) - 1,
    "Klammer auflösen: 2x − 6 < 5x + 9. 5x abziehen: −3x − 6 < 9. 6 addieren: −3x < 15. Durch −3 teilen und umdrehen: x > −5. Intervall ]−5; ∞[.",
    [B("(9 + 6) / 3", "das Minus vor 3x übersehen"), B("(9 + 3) / -3", "die Klammer zu 2x − 3 aufgelöst")]),
    lp=LP, idee="intervall_rechnen", schema=True)

# ───────── pruefen ─────────
neu(T, "pruefen", "test", "fehler", L(
    "Lea löst 14 − 4x ≥ 2. Zeile 1: 14 abziehen: −4x ≥ −12. Zeile 2: Durch −4 teilen: x ≥ 3. Zeile 3: Probe mit x = 0: 14 − 0 = 14, und 14 ≥ 2 stimmt. "
    "Zeile 4: Also ist x ≥ 3 die Lösung. In welcher Zeile steckt der erste Fehler, und wie viele ganze Zahlen von −5 bis 5 (einschließlich) erfüllen die Ungleichung?",
    "Fehler in Zeile □; Anzahl: □", [2, 9], ["2", "3 - (-5) + 1"], [2, len(_ganz("14 - 4*x", ">=", "F(2)", -5, 5))],
    "Zeile 1 stimmt. In Zeile 2 wird durch −4 geteilt, ohne das Zeichen umzudrehen; richtig ist x ≤ 3. Die Probe in Zeile 3 ist richtig gerechnet und passt nicht zu Leas Ergebnis: 0 erfüllt die Ungleichung, liegt aber nicht in x ≥ 3. "
    "Von −5 bis 5 erfüllen −5, −4, …, 3 die Ungleichung, das sind 9 Zahlen.",
    {0: [(3, "die Probe in Zeile 3 für falsch gehalten; sie ist richtig gerechnet", "3"), (4, "erst den Schluss in Zeile 4 für falsch gehalten", "4")],
     1: [(3, "Leas Lösung x ≥ 3 gezählt: 3, 4, 5", "5 - 3 + 1"), (8, "die Grenze 3 nicht mitgezählt", "3 - (-5)")]}),
    form="fehler_detektiv", lp=LP, idee="probe_widerspricht", schema=False)
neu(T, "pruefen", "korrektur", "umkehr", Z(
    "In der Ungleichung 3x + c < 20 ist c eine feste Zahl. Ihre Lösung ist x < 4. Prüfe an der Grenze: Welche Zahl ist c?",
    8, "20 - 3 * 4", next(c for c in range(-50, 51) if all(_erfuellt(f"3*x + {c}", "<", "F(20)", F(k, 20)) == (F(k, 20) < 4) for k in range(-400, 401))),
    "An der Grenze 4 sind beide Seiten gleich: 3 · 4 + c = 20, also c = 8. Probe: 3x + 8 < 20 gibt 3x < 12 und x < 4.",
    [B("20 - 4", "die 3 vor dem x vergessen"), B("20 + 3 * 4", "12 addiert statt abgezogen")]),
    form="umkehren", lp=LP, idee="zahl_aus_grenze", schema=False)
neu(T, "pruefen", "korrektur", "einkleidung", Z(
    "Für eine Party kauft Ben Getränke für 12 € und Pizzen zu je 7 €. Er will weniger als 50 € ausgeben; für x Pizzen gilt 12 + 7x < 50. Ben glaubt, dass 6 Pizzen noch gehen. "
    "Mache die Probe: Wie viel Euro kosten die Getränke und 6 Pizzen zusammen?",
    54, "12 + 7 * 6", 12 + 7 * 6,
    "12 + 7 · 6 = 12 + 42 = 54 €. 54 < 50 ist falsch: 6 Pizzen gehen nicht. Aus 12 + 7x < 50 folgt 7x < 38 und x < 5,43; es gehen höchstens 5 Pizzen (12 + 35 = 47 €).",
    [B("7 * 6", "die Getränke vergessen"), B("(12 + 7) * 6", "Punkt vor Strich nicht beachtet")], einheit="€"),
    form="bruecke", lp=LP, idee="sachprobe", schema=False)
neu(T, "pruefen", "sicherung", "begruenden", W(
    "Sam hat 2x + 3 > 11 gelöst und x > 4 erhalten. Zur Probe setzt er nur x = 10 ein: 23 > 11 stimmt. Welche Aussage über diese Probe stimmt?",
    "Sie zeigt nur, dass 10 eine Lösung ist; ob die Grenze 4 stimmt, sieht man erst an Zahlen wie 4 und 5.",
    [("Sie zeigt, dass x > 4 richtig ist; eine eingesetzte Zahl hat die Ungleichung erfüllt.", "geglaubt, eine passende Probe beweise die ganze Lösung; auch x > 2 würde die Probe mit 10 bestehen"),
     ("Sie zeigt, dass x > 4 falsch ist; 10 liegt viel zu weit von der Grenze 4 entfernt.", "geglaubt, die Probezahl müsse nahe am Ergebnis liegen, sonst sei es falsch; 10 erfüllt die Ungleichung"),
     ("Sie zeigt, dass auch die Grenze 4 eine Lösung ist; 4 ist kleiner als 10.", "die Grenze für eine Lösung gehalten; 2 · 4 + 3 = 11, und 11 > 11 ist falsch")],
    "Eine Probe weit weg von der Grenze zeigt nur, dass diese eine Zahl passt. Ob die Grenze stimmt, prüft man nahe daran: x = 4 gibt 11 > 11, falsch; x = 5 gibt 13 > 11, stimmt. "
    "Erst damit ist x > 4 bestätigt. Auch mit dem falschen Ergebnis x > 2 hätte die Probe mit 10 gepasst.",
    lambda: _erfuellt("2*x + 3", ">", "F(11)", 10) and not _erfuellt("2*x + 3", ">", "F(11)", 4) and _erfuellt("2*x + 3", ">", "F(11)", 5), pos=1),
    lp=LP, idee="probe_nahe_grenze", schema=False)
neu(T, "pruefen", "sicherung", "mehrschritt", Z(
    "Bestimme die größte ganze Zahl x mit 17 − 3x > 2 und prüfe dein Ergebnis an der Grenze.",
    4, "(17 - 2) / 3 - 1", max(_ganz("17 - 3*x", ">", "F(2)")),
    "17 abziehen: −3x > −15. Durch −3 teilen und umdrehen: x < 5. Die 5 gehört nicht dazu, die größte ganze Zahl ist 4. Probe: 17 − 12 = 5 > 2 stimmt; 17 − 15 = 2 > 2 ist falsch.",
    [B("15 / 3", "die Grenze 5 selbst genommen"), B("17 - 2", "nach dem Abziehen nicht durch −3 geteilt")]),
    lp=LP, idee="groesste_loesung", schema=True)

# ───────── sachaufgabe ─────────
neu(T, "sachaufgabe", "test", "transfer", L(
    "Ein Kino-Abo kostet 15 € im Monat; mit Abo kostet dann jeder Film 4 €. Ohne Abo kostet jeder Film 9 €. Ab wie vielen Filmen im Monat ist das Abo billiger? "
    "Und wie viel Euro spart man mit dem Abo bei genau dieser Zahl von Filmen?",
    "ab □ Filmen; Ersparnis: □ €", [4, 5], ["15 / (9 - 4) + 1", "9 * 4 - (15 + 4 * 4)"],
    [min(n for n in range(0, 50) if 15 + 4 * n < 9 * n), 9 * 4 - (15 + 4 * 4)],
    "Das Abo ist billiger, wenn 15 + 4x < 9x. 4x abziehen: 15 < 5x, also x > 3. Bei 3 Filmen kosten beide 27 €, das Abo ist dann nicht billiger. Ab 4 Filmen: ohne Abo 36 €, mit Abo 15 + 16 = 31 €, Ersparnis 5 €.",
    {0: [(3, "die Grenze mitgenommen; bei 3 Filmen sind beide gleich teuer", "15 / 5"), (2, "den Abo-Preis durch den Preis ohne Abo geteilt und abgerundet", "2")],
     1: [(0, "die Ersparnis bei 3 Filmen berechnet, dort sind beide gleich", "9 * 3 - (15 + 4 * 3)"), (20, "nur die Filmpreise verglichen: 4 · (9 − 4)", "4 * (9 - 4)")]}),
    lp=LP, idee="tarifvergleich", schema=False)
neu(T, "sachaufgabe", "korrektur", "einkleidung", Z(
    "Ein Ruderboot trägt höchstens 450 kg. Die Bootsführerin wiegt 70 kg, jeder Sack Sand wiegt 25 kg. Wie viele Säcke darf sie höchstens mitnehmen?",
    15, "(450 - 70 - 5) / 25", max(n for n in range(0, 100) if 70 + 25 * n <= 450),
    "70 + 25x ≤ 450. 70 abziehen: 25x ≤ 380. Durch 25 teilen: x ≤ 15,2. Nur ganze Säcke, also abrunden: höchstens 15 Säcke (70 + 375 = 445 kg). 16 Säcke wären mit ihr 470 kg.",
    [B("16", "aufgerundet; 16 Säcke sind mit der Bootsführerin 470 kg"), B("450 / 25", "die Bootsführerin vergessen: 450 : 25 = 18")], einheit="Säcke"),
    lp=LP, idee="hoechstens_abrunden", schema=True)
neu(T, "sachaufgabe", "korrektur", "darstellung", Z(
    "Ein Handwerker berechnet 30 € für die Anfahrt und 45 € für jede angefangene Stunde. Ab wie vielen Stunden ist seine Rechnung mehr als 200 €? Gib die kleinste ganze Zahl an.",
    4, "(200 - 30 + 10) / 45", min(n for n in range(0, 100) if 30 + 45 * n > 200),
    "„Mehr als 200 €“: 30 + 45x > 200. 30 abziehen: 45x > 170. Durch 45 teilen: x > 3,7… Die kleinste ganze Zahl darüber ist 4 (30 + 180 = 210 €). Hier wird aufgerundet, weil „mehr als“ gefragt ist; 3 Stunden kosten nur 165 €. Ohne Anfahrt käme 200 : 45 = 4,4… heraus.",
    [B("3", "wie bei „höchstens“ abgerundet; 3 Stunden kosten nur 165 €"), B("4 + 1", "die Anfahrt vergessen und dann aufgerundet")], einheit="h"),
    lp=LP, idee="mehr_als_aufrunden", schema=False)
neu(T, "sachaufgabe", "sicherung", "transfer", Z(
    "Für ein Schulfest braucht man mindestens 150 Brötchen. Der Bäcker liefert nur volle Tüten zu je 12 Brötchen. Wie viele Tüten muss man mindestens bestellen?",
    13, "156 / 12", min(n for n in range(0, 100) if 12 * n >= 150),
    "„Mindestens 150“: 12x ≥ 150, also x ≥ 12,5. Nur volle Tüten, also aufrunden: 13 Tüten (156 Brötchen). Mit 12 Tüten wären es nur 144 Brötchen. Bei „mindestens“ rundet man hier auf, nicht ab.",
    [B("144 / 12", "abgerundet wie bei „höchstens“; 12 Tüten sind nur 144 Brötchen"), B("150 - 12", "12 abgezogen statt geteilt")], einheit="Tüten"),
    lp=LP, idee="mindestens_aufrunden", schema=False)
neu(T, "sachaufgabe", "sicherung", "umkehr", Z(
    "Ein Paket darf höchstens 20 kg wiegen. Der Karton wiegt 2 kg. Es sollen 25 gleich schwere Bücher hinein. Wie viel Kilogramm darf ein Buch höchstens wiegen?",
    0.72, "(20 - 2) / 25", F(20 - 2, 25),
    "2 + 25x ≤ 20. 2 abziehen: 25x ≤ 18. Durch 25 teilen: x ≤ 0,72. Ein Buch darf höchstens 0,72 kg wiegen. Probe: 2 + 25 · 0,72 = 20.",
    [B("20 / 25", "den Karton vergessen"), B("(20 + 2) / 25", "den Karton addiert statt abgezogen")], einheit="kg"),
    form="umkehren", lp=LP, idee="hoechstmasse", schema=False)
