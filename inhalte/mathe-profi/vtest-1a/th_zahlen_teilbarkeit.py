T = "zahlen.teilbarkeit"
BS = "id.zahlen.bausteine"
LP = "M5 3"
# Welle 2 (30.11.), Kind 1: Verstehens-Aufgaben zu zahlen.teilbarkeit, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle2-zahlen.teilbarkeit.md): teiler, endziffer, neunerregel, primzahl (Muster VRVRVVR nach rollend-einheiten „lz“).


def teiler(n):
    return [t for t in range(1, n + 1) if n % t == 0]


def prim(n):
    return len(teiler(n)) == 2


# ═════════ teiler ═════════
neu(T, "teiler", "test", "rueckwaerts", Z(
    "Eine Zahl hat genau 3 Teiler. Einer ihrer Teiler ist 7. Welche Zahl ist es?",
    49, "7 * 7", lambda: next(n for n in range(1, 1000) if len(teiler(n)) == 3 and n % 7 == 0),
    "Teiler kommen in Paaren. Eine ungerade Anzahl gibt es nur, wenn ein Paar aus zwei gleichen Zahlen besteht, wie 4 · 4 bei 16. "
    "Die drei Teiler sind 1, die Zahl selbst und die Zahl in der Mitte. Ist 7 der mittlere Teiler, ist die Zahl 7 · 7 = 49 mit den Teilern 1, 7, 49. Ist 7 die Zahl selbst, hat sie nur 2 Teiler.",
    [(21, "Gedacht, die Teiler seien 1, 3 und 7; 21 hat aber noch den Teiler 21 selbst", "3 * 7"),
     (14, "Gedacht, die Teiler seien 1, 2 und 7; 14 hat aber noch den Teiler 14 selbst", "2 * 7"),
     (7, "Die 7 selbst genannt; 7 hat aber nur 2 Teiler, 1 und 7", "7")]),
    regel=BS, lehrplan=LP, idee="drei_teiler_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="themen teiler (Fehlerbild) „Bei 16 = 4 · 4 zählt die 4 nur einmal“; Teiler-Aufgaben „Wie viele Teiler hat …?“",
    unterschied="Dort wird zu einer Zahl die Zahl der Teiler bestimmt; hier umgekehrt aus der Zahl der Teiler (ungerade) auf die Zahl geschlossen. Warum kein Schema: Man muss die Paar-Regel umkehren und das gleiche Paar als Grund erkennen.")
neu(T, "teiler", "korrektur", "umkehr", Z(
    "Ein Kind sucht die Teiler von 36 und schreibt die Teilerpaare 2 · 18, 3 · 12, 4 · 9 und 6 · 6 auf. Es sagt: „36 hat 8 Teiler.“ Wie viele Teiler hat 36 wirklich?",
    9, "2 * 5 - 1", lambda: len(teiler(36)),
    "Das Kind hat das Paar 1 · 36 vergessen; 1 und die Zahl selbst sind immer Teiler. Mit ihm sind es 5 Paare. "
    "Das Paar 6 · 6 besteht aus zwei gleichen Zahlen, die 6 zählt nur einmal. Also 2 · 5 − 1 = 9 Teiler: 1, 2, 3, 4, 6, 9, 12, 18, 36.",
    [(8, "Wie das Kind gezählt: 1 und 36 vergessen, die 6 doppelt", "4 * 2"),
     (10, "1 und 36 dazugenommen, aber die 6 doppelt gezählt: 5 · 2", "5 * 2"),
     (7, "1 und 36 vergessen, die 6 einmal gezählt: 4 · 2 − 1", "4 * 2 - 1")]),
    regel=BS, lehrplan=LP, idee="paar_fehler_zaehlen", bauplan="b", schema=False, alt=None,
    bestand="themen teiler (Fehlerbild) „1 und 12 vergessen … Bei 16 = 4 · 4 zählt die 4 nur einmal“",
    unterschied="Dort stehen die beiden Fehler als Merksatz; hier macht ein Kind beide zugleich, und die Fehlbilder trennen sie. Warum kein Schema: Gefragt ist, die Zählung des Kindes zu berichtigen, nicht neu zu suchen.")
neu(T, "teiler", "korrektur", "darstellung", Z(
    "Die Teiler einer Zahl, der Größe nach: 1, 2, 4, 5, □, 20. Ein Teiler fehlt. Welche Zahl gehört in das Kästchen?",
    10, "20 // 2", lambda: [t for t in teiler(20) if t not in (1, 2, 4, 5, 20)][0],
    "Der größte Teiler ist die Zahl selbst: 20. Teiler kommen in Paaren: 1 · 20, 2 · 10, 4 · 5. "
    "Der Partner von 2 fehlt noch: 20 : 2 = 10.",
    [(8, "Die Reihe 1, 2, 4 als Verdoppeln fortgesetzt: 4 · 2", "4 * 2"),
     (15, "Gedacht, nach 5 komme das Vielfache 15", "5 * 3")]),
    form="umkehren", regel=BS, lehrplan=LP, idee="fehlender_partner", bauplan="d", schema=False, alt=None,
    bestand="themen teiler „Wie viele Teiler hat …?“ (Liste aufschreiben)",
    unterschied="Dort wird die Liste selbst erstellt; hier ist sie fast vollständig, und man muss erst die Zahl (der größte Teiler) erkennen und dann den fehlenden Partner finden. Warum kein Schema: Die Zahl selbst ist nicht genannt.")
neu(T, "teiler", "sicherung", "einkleidung", Z(
    "Beim Sportfest werden 48 Kinder auf Mannschaften verteilt. Alle Mannschaften sind gleich groß und haben mindestens 2, aber höchstens 10 Kinder. Welche Anzahl an Mannschaftsgrößen kommt dafür in Frage?",
    5, "5", lambda: sum(1 for t in teiler(48) if 2 <= t <= 10),
    "Möglich sind die Teiler von 48 von 2 bis 10. Teilerpaare: 1 · 48, 2 · 24, 3 · 16, 4 · 12, 6 · 8. "
    "Zwischen 2 und 10 liegen 2, 3, 4, 6 und 8. Das sind 5 Mannschaftsgrößen.",
    [(4, "Einen der Teiler vergessen, weil er in seinem Teilerpaar hinten steht", "5 - 1"),
     (10, "Alle Teiler von 48 gezählt, ohne die Grenzen zu beachten", "10")]),
    form="bruecke", regel=BS, lehrplan=LP, idee="gruppen_als_teiler", bauplan="h", schema=True, alt=None,
    bestand="themen teiler (Erklärung) „12 Muffins … gleichmäßig auf Teller“; Teiler-Aufgaben mit Einkleidung",
    unterschied="Gleiche Leistung wie der Bestand (Teiler suchen), mit Grenzen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "teiler", "sicherung", "begruenden", W(
    "Wann hat eine Zahl eine ungerade Anzahl von Teilern?",
    "Wenn ein Teilerpaar aus zwei gleichen Zahlen besteht",
    [("Nie, denn Teiler kommen immer in Paaren vor", "Das Paar aus zwei gleichen Zahlen übersehen; 9 hat die Teiler 1, 3, 9", len(teiler(9)) == 3),
     ("Wenn die Zahl selbst eine ungerade Zahl ist", "Die Zahl und die Anzahl ihrer Teiler verwechselt; 15 hat 4 Teiler", len(teiler(15)) == 4),
     ("Wenn die Zahl groß genug ist, zum Beispiel über 100", "Gedacht, die Größe entscheide; 13 hat weniger Teiler als 12", len(teiler(13)) < len(teiler(12)))],
    "Teiler kommen in Paaren, jedes Paar bringt zwei Teiler. Nur wenn ein Paar aus zwei gleichen Zahlen besteht, wie 3 · 3 bei 9, zählt dieser Teiler einmal. "
    "Dann ist die Anzahl ungerade, sonst gerade. Beispiele: 9 hat 3 Teiler, 15 hat 4, 16 hat 5.",
    all((len(teiler(n)) % 2 == 1) == any(t * t == n for t in range(1, n + 1)) for n in range(1, 400))),
    regel=BS, lehrplan=LP, idee="ungerade_anzahl_begruenden", bauplan="a", schema=False, alt=None,
    bestand="themen teiler (Erklärung) „Teiler findest du in Paaren“",
    unterschied="Dort wird die Paar-Regel zum Finden benutzt; hier wird mit ihr begründet, wann die Anzahl ungerade ist. Warum kein Schema: Allgemeine Begründung, keine Zahl gegeben.")
# ═════════ endziffer ═════════
neu(T, "endziffer", "test", "begruenden", W(
    "Eine vierstellige Zahl ist durch 2 teilbar und auch durch 5. Was weißt du sicher über diese Zahl?",
    "Sie ist durch 10 teilbar.",
    [("Ihre Endziffer ist 5.", "Nur an die 5 gedacht; mit Endziffer 5 ist eine Zahl ungerade und nicht durch 2 teilbar", 1235 % 2 == 1),
     ("Ihre Endziffer ist 2 oder 5.", "Die Regeln für 2 und 5 einzeln genommen statt zusammen; mit Endziffer 2 ist sie nicht durch 5 teilbar", 1232 % 5 != 0),
     ("Ihre erste Ziffer ist gerade.", "Auf die falsche Ziffer geschaut; es zählt nur die letzte, zum Beispiel 3 450", 3450 % 10 == 0)],
    "Durch 2 teilbar heißt: Die Endziffer ist gerade (0, 2, 4, 6, 8). Durch 5 teilbar heißt: Die Endziffer ist 0 oder 5. "
    "Beides zugleich geht nur mit der Endziffer 0. Endziffer 0 heißt: durch 10 teilbar.",
    all((n % 2 == 0 and n % 5 == 0) == (n % 10 == 0) for n in range(1000, 10000))), regel=BS, lehrplan=LP, idee="zwei_regeln_zusammen", bauplan="g", schema=False, alt=None,
    bestand="themen endziffer (Erklärung) „Endziffer 0 heißt auch: durch 5 und 10“",
    unterschied="Dort wird von 0 auf 2, 5, 10 geschlossen (vorwärts); hier umgekehrt von 2 und 5 auf die Endziffer und damit auf 10. Warum kein Schema: Keine Zahl gegeben, die beiden Regeln müssen verknüpft werden.")
neu(T, "endziffer", "korrektur", "umkehr", W(
    "Ein Kind sagt: „4 627 ist durch 2 teilbar, weil die 4 vorne gerade ist.“ Welche Antwort stimmt?",
    "Nicht durch 2 teilbar: Die Endziffer 7 ist ungerade.",
    [("Durch 2 teilbar: Die erste Ziffer 4 ist gerade.", "Wie das Kind auf die erste statt auf die letzte Ziffer geschaut", 4627 % 2 == 1),
     ("Durch 2 teilbar: Die Ziffer 6 in der Mitte ist gerade.", "Auf eine Ziffer in der Mitte geschaut; es zählt nur die Endziffer", 4627 % 2 == 1),
     ("Das kann man nicht sagen, ohne zu teilen.", "Die Regel mit der Endziffer nicht benutzt; sie entscheidet sofort", None)],
    "Für die Teilbarkeit durch 2 zählt nur die Endziffer. Die Endziffer von 4 627 ist 7, also ungerade. "
    "4 627 ist nicht durch 2 teilbar (4 627 : 2 = 2 313 Rest 1). Die 4 vorne spielt keine Rolle.",
    4627 % 2 == 1), regel=BS, lehrplan=LP, idee="nur_die_letzte_ziffer", bauplan="b", schema=False, alt=None,
    bestand="themen endziffer (Fehlerbild) „2 465 beginnt mit einer geraden 2, ist aber nicht durch 2 teilbar“",
    unterschied="Dort ist der Fehler erklärt; hier wird die Fehlbegründung eines Kindes beurteilt, mit Ablenkern für jede Ziffer und für „erst teilen“. Warum kein Schema: Gefragt ist das Urteil über die Begründung.")
neu(T, "endziffer", "korrektur", "umkehr", Z(
    "In der Zahl 2 81□ fehlt die Endziffer. Die Zahl ist durch 5 teilbar, aber nicht durch 10. Welche Ziffer gehört in das Kästchen?",
    5, "5", lambda: next(z for z in range(10) if (2810 + z) % 5 == 0 and (2810 + z) % 10 != 0),
    "Durch 5 teilbar: Endziffer 0 oder 5. Durch 10 teilbar: Endziffer 0. "
    "Durch 5, aber nicht durch 10, geht also nur mit der Endziffer 5: 2 815.",
    [(0, "Die Endziffer 0 gewählt; dann ist die Zahl auch durch 10 teilbar", "0"),
     (2, "Gedacht, eine gerade Endziffer passe zu „nicht durch 10“; mit 2 ist die Zahl nicht durch 5 teilbar", "2")]),
    form="umkehren", regel=BS, lehrplan=LP, idee="endziffer_rueckwaerts", bauplan="c", schema=False, alt=None,
    bestand="themen endziffer (Erklärung) „2 465 hat die Endziffer 5. Von 2, 5 und 10 nur durch 5“",
    unterschied="Dort wird aus der Endziffer die Teilbarkeit bestimmt; hier umgekehrt aus der Teilbarkeit die Endziffer. Warum kein Schema: Umkehrung der geübten Richtung mit einer Ausschluss-Bedingung.")
neu(T, "endziffer", "sicherung", "mehrschritt", Z(
    "In einer Kasse liegen fünf Beträge: 340 Cent, 455 Cent, 1 002 Cent, 7 005 Cent und 8 760 Cent. Wie viele dieser Beträge kann man genau in 5-Cent-Münzen auszahlen?",
    4, "4", lambda: sum(1 for n in (340, 455, 1002, 7005, 8760) if n % 5 == 0),
    "Genau in 5-Cent-Münzen geht es, wenn der Betrag durch 5 teilbar ist, also bei der Endziffer 0 oder 5. Endziffer 0: 340 und 8 760. Endziffer 5: 455 und 7 005. "
    "1 002 endet auf 2. Es sind 4 Beträge.",
    [(2, "Nur die Endziffer 0 gezählt", "4 - 2"),
     (3, "Die 7 005 übersehen, weil in der Mitte Nullen stehen", "4 - 1")]),
    form="verfahren_waehlen", regel=BS, lehrplan=LP, idee="endziffer_zaehlen", bauplan="g", schema=True, alt=None,
    bestand="themen endziffer „Ist … durch 5 teilbar?“ (einzelne Zahlen)",
    unterschied="Gleiche Leistung wie der Bestand, für fünf Zahlen gezählt. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "endziffer", "sicherung", "transfer", Z(
    "Aus den Ziffernkarten 3, 0, 5 und 8 wird eine vierstellige Zahl gelegt. Jede Karte kommt genau einmal vor, die 0 steht nicht vorne. Wie viele solche Zahlen sind durch 10 teilbar?",
    6, "3 * 2 * 1", lambda: sum(1 for a in "358" for b in "0358" for c in "0358" for d in "0358" if len({a, b, c, d}) == 4 and int(a + b + c + d) % 10 == 0),
    "Durch 10 teilbar heißt: Die Endziffer ist 0. Die 0 liegt also hinten. Vorne stehen 3, 5 und 8 in irgendeiner Reihenfolge. "
    "Für die erste Stelle gibt es 3 Möglichkeiten, für die zweite noch 2, für die dritte 1: 3 · 2 · 1 = 6 Zahlen, zum Beispiel 3 580 und 8 530.",
    [(10, "Durch 5 statt durch 10 geprüft: auch die Endziffer 5 mitgezählt, 6 + 4", "6 + 2 * 2"),
     (18, "Alle erlaubten Zahlen gezählt, nicht nur die durch 10 teilbaren: 3 · 3 · 2 · 1", "3 * 3 * 2 * 1")]),
    regel=BS, lehrplan=LP, idee="ziffernkarten_endziffer", bauplan="e", schema=False, alt=None,
    bestand="themen endziffer (Erklärung) Stellentafel 3 470",
    unterschied="Dort wird eine gegebene Zahl geprüft; hier werden Zahlen gebaut, die die Regel erfüllen; die Endziffer legt eine Karte fest. Warum kein Schema: Kein Bestandsformat; man muss die Regel als Bauanleitung benutzen.")
# ═════════ neunerregel ═════════
neu(T, "neunerregel", "test", "rueckwaerts", Z(
    "In der Zahl 4 7□2 fehlt eine Ziffer. Die Zahl soll durch 9 teilbar sein. Welche Ziffer gehört in das Kästchen?",
    5, "18 - (4 + 7 + 2)", lambda: next(z for z in range(10) if (4702 + 10 * z) % 9 == 0),
    "Nach der Neunerregel muss die Quersumme durch 9 teilbar sein. Die bekannten Ziffern ergeben 4 + 7 + 2 = 13. "
    "Die nächste Zahl der Neunerreihe über 13 ist 18, also fehlt 18 − 13 = 5. Die übernächste, 27, bräuchte 14, das ist keine Ziffer. Die Zahl ist 4 752.",
    [(2, "Nur auf Teilbarkeit durch drei geachtet: Mit der 2 passt die Quersumme zur Dreierreihe, aber nicht zur Neunerreihe", "15 - (4 + 7 + 2)"),
     (9, "Gedacht, eine 9 mache die Zahl durch 9 teilbar", "9")]),
    regel=BS, lehrplan=LP, idee="fehlende_ziffer_neun", bauplan="c", schema=False, alt=None,
    bestand="themen neunerregel (Erklärung) „Quersumme von 2 754: 2 + 7 + 5 + 4 = 18 …“",
    unterschied="Dort wird für eine fertige Zahl geprüft; hier rückwärts eine fehlende Ziffer so gewählt, dass die Regel erfüllt ist, und es gibt nur eine passende Ziffer. Warum kein Schema: Umkehrung der Regel, die Ziffer ist nicht durch Prüfen einer Zahl zu finden.")
neu(T, "neunerregel", "korrektur", "umkehr", W(
    "Ein Kind sagt: „2 172 ist durch 9 teilbar, weil die Quersumme 12 durch 3 teilbar ist.“ Welche Antwort stimmt?",
    "Nicht durch 9 teilbar: Die Quersumme 12 ist nicht durch 9 teilbar.",
    [("Durch 9 teilbar: Die Quersumme 12 ist durch 3 teilbar.", "Wie das Kind die Regel für 3 mit der für 9 verwechselt", 2172 % 9 != 0),
     ("Durch 9 teilbar: 2 172 ist gerade.", "Gerade mit durch 9 teilbar verwechselt", 2172 % 9 != 0),
     ("Nicht durch 3 teilbar: 12 gehört nicht zur Neunerreihe.", "Die Regel für 3 mit der für 9 vermischt; 2 172 ist durch 3 teilbar", 2172 % 3 == 0)],
    "Für 9 zählt, ob die Quersumme durch 9 teilbar ist. 2 + 1 + 7 + 2 = 12, und 12 ist nicht durch 9 teilbar. "
    "Also ist 2 172 nicht durch 9 teilbar. Durch 3 ist sie teilbar, denn 12 ist durch 3 teilbar.",
    2172 % 9 != 0 and 2172 % 3 == 0), regel=BS, lehrplan=LP, idee="drei_ist_nicht_neun", bauplan="b", schema=False, alt=None,
    bestand="themen neunerregel (Fehlerbild) „Durch 3 teilbar heißt nicht durch 9 teilbar: 12 hat die Quersumme 3 …“",
    unterschied="Dort wird der Fehler an der 12 erklärt; hier begründet ein Kind falsch, und die Ablenker trennen Regel für 3, Regel für 9 und „gerade“. Warum kein Schema: Gefragt ist das Urteil über eine Begründung.")
neu(T, "neunerregel", "korrektur", "darstellung", W(
    "Die vier Zahlen unterscheiden sich nur in der letzten Ziffer. Welche von ihnen ist durch 3 teilbar, aber nicht durch 9?",
    "4 512",
    [("4 518", "Quersumme 18 ist durch 9 teilbar, also ist 4 518 auch durch 9 teilbar", 4518 % 9 == 0),
     ("4 519", "Die Endziffer 9 mit der Neunerregel verwechselt; Quersumme 19, weder durch 3 noch durch 9", 4519 % 3 != 0),
     ("4 514", "Gedacht, eine gerade Zahl sei durch 3 teilbar; Quersumme 14", 4514 % 3 != 0)],
    "Quersummen: 4 512 hat 12, 4 518 hat 18, 4 519 hat 19, 4 514 hat 14. Durch 3 teilbar sind 12 und 18, durch 9 nur 18. "
    "Also ist 4 512 durch 3, aber nicht durch 9 teilbar.",
    4512 % 3 == 0 and 4512 % 9 != 0), regel=BS, lehrplan=LP, idee="drei_ja_neun_nein", bauplan="d", schema=False, alt=None,
    bestand="themen neunerregel „Ist … durch 9 teilbar?“; quersumme „Ist … durch 3 teilbar?“",
    unterschied="Dort wird je eine Regel an einer Zahl geprüft; hier müssen beide Regeln zugleich angewendet und gegeneinander gestellt werden. Warum kein Schema: Die vier Zahlen unterscheiden sich nur in der Endziffer, die Endziffer allein entscheidet nichts.")
neu(T, "neunerregel", "sicherung", "einkleidung", Z(
    "Ein Bäcker backt an vier Tagen 3 456, 7 281, 5 013 und 6 663 Brötchen. Er packt immer 9 Brötchen in eine Tüte. An wie vielen Tagen bleibt kein Brötchen übrig?",
    3, "3", lambda: sum(1 for n in (3456, 7281, 5013, 6663) if n % 9 == 0),
    "Kein Brötchen bleibt übrig, wenn die Zahl durch 9 teilbar ist. Quersummen: 3 456 hat 18, 7 281 hat 18, 5 013 hat 9, 6 663 hat 21. "
    "18, 18 und 9 sind durch 9 teilbar, 21 nicht. An 3 Tagen bleibt nichts übrig.",
    [(4, "Auch 6 663 gezählt, weil ihre Quersumme durch drei teilbar ist", "3 + 1"),
     (2, "Die 5 013 übersehen, weil ihre Quersumme 9 klein ist", "3 - 1")]),
    form="bruecke", regel=BS, lehrplan=LP, idee="neunerregel_zaehlen", bauplan="h", schema=True, alt=None,
    bestand="themen neunerregel (Erklärung) „Ein Bäcker hat 2 754 Brötchen und packt immer 9 in eine Tüte“",
    unterschied="Gleiche Leistung wie die Erklärung, für vier Zahlen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "neunerregel", "sicherung", "begruenden", W(
    "Eine Zahl ist durch 3 teilbar. Was weißt du dann über ihre Teilbarkeit durch 9?",
    "Manchmal ja, manchmal nein, wie 18 und 21 zeigen.",
    [("Sie ist dann immer auch durch 9 teilbar.", "Die Regel umgedreht; 21 ist durch 3, aber nicht durch 9 teilbar", 21 % 3 == 0 and 21 % 9 != 0),
     ("Sie ist dann nie durch 9 teilbar.", "Übersehen, dass jede Zahl der Neunerreihe auch durch 3 teilbar ist, zum Beispiel 18", 18 % 3 == 0 and 18 % 9 == 0),
     ("Sie ist durch 9 teilbar, wenn sie gerade ist.", "Gerade mit durch 9 teilbar vermischt; 12 ist gerade und durch 3 teilbar, aber nicht durch 9", 12 % 9 != 0)],
    "Jede Zahl, die durch 9 teilbar ist, ist auch durch 3 teilbar. Umgekehrt gilt das nicht. "
    "18 ist durch 3 und durch 9 teilbar, 21 ist durch 3, aber nicht durch 9 teilbar. Also: manchmal ja, manchmal nein.",
    18 % 9 == 0 and 21 % 9 != 0 and 18 % 3 == 21 % 3 == 0), regel=BS, lehrplan=LP, idee="neun_folgt_nicht_aus_drei", bauplan="f", schema=False, alt=None,
    bestand="themen neunerregel (Erklärung) „Jede Zahl, die durch 9 teilbar ist, ist auch durch 3 teilbar“",
    unterschied="Dort die eine Richtung als Merksatz; hier die umgekehrte Richtung beurteilt (immer – manchmal – nie). Warum kein Schema: Allgemeines Urteil, keine Zahl gegeben.")
# ═════════ primzahl ═════════
neu(T, "primzahl", "test", "begruenden", Z(
    "Lisa sagt: „Die ungeraden Zahlen 91, 93, 97 und 99 sind alle Primzahlen. Nur 95 nicht, weil sie auf 5 endet.“ Wie viele der Zahlen 91, 93, 95, 97 und 99 sind wirklich Primzahlen?",
    1, "1", lambda: sum(1 for n in (91, 93, 95, 97, 99) if prim(n)),
    "93 hat die Quersumme 12, ist also durch 3 teilbar. 99 hat die Quersumme 18, auch durch 3 teilbar. 95 ist durch 5 teilbar. "
    "91 ist ungerade, Quersumme 10, Endziffer 1, aber 7 · 13 = 91. Nur 97 bleibt: Prüfzahlen 2, 3, 5, 7 gehen nicht, 10 · 10 = 100 ist größer. Es ist 1 Primzahl.",
    [(4, "Wie Lisa gedacht, jede ungerade Zahl ohne Endziffer 5 sei eine Primzahl", "4"),
     (2, "Die 91 für eine Primzahl gehalten; sie hat aber mehr als zwei Teiler", "1 + 1")]),
    regel=BS, lehrplan=LP, idee="ungerade_ist_nicht_prim", bauplan="b", schema=False, alt=None,
    bestand="themen primzahl (Fehlerbild) „Nicht jede ungerade Zahl ist eine Primzahl. 9 Muffins …“; „Ist 53 eine Primzahl?“",
    unterschied="Dort eine Zahl geprüft; hier fünf ungerade Zahlen mit einer falschen Regel eines Kindes, und die 91 widersteht allen schnellen Regeln (2, 3, 5), erst die 7 entscheidet. Warum kein Schema: Die Falle 91 verlangt, die Prüfzahlen bis zum Ende zu gehen.")
neu(T, "primzahl", "korrektur", "umkehr", Z(
    "Ein Kind sagt: „51 ist eine Primzahl, denn 51 ist ungerade und endet nicht auf 5.“ Durch welche kleinste Primzahl ist 51 teilbar?",
    3, "3", lambda: next(p for p in range(2, 52) if prim(p) and 51 % p == 0),
    "Die Quersumme von 51 ist 5 + 1 = 6, und 6 ist durch 3 teilbar. Also ist 51 durch 3 teilbar: 51 = 3 · 17. "
    "51 hat mehr als zwei Teiler und ist keine Primzahl. Durch 2 ist 51 nicht teilbar, weil die Endziffer ungerade ist.",
    [(17, "Den größeren Teiler des Paars 3 · 17 genannt: 51 : 3", "51 // 3"),
     (7, "Gedacht, 51 sei durch 7 teilbar; es bleibt aber ein Rest", "7")]),
    regel=BS, lehrplan=LP, idee="quersumme_entlarvt", bauplan="b", schema=False, alt=None,
    bestand="themen primzahl „Ist … eine Primzahl?“; Erklärung „53 ist ungerade, Quersumme 8 …“",
    unterschied="Dort wird geprüft, ob eine Zahl prim ist; hier ist die falsche Begründung eines Kindes gegeben und der kleinste Primteiler gesucht, den die Quersumme verrät. Warum kein Schema: Die Fehlbegründung lenkt auf 2 und 5, der Weg über die 3 muss selbst gewählt werden.")
neu(T, "primzahl", "korrektur", "darstellung", W(
    "Gibt es eine gerade Primzahl?",
    "Ja, genau eine: die 2.",
    [("Nein, gerade Zahlen sind durch 2 teilbar.", "Übersehen, dass die 2 selbst nur die Teiler 1 und 2 hat", prim(2)),
     ("Ja, alle geraden Zahlen bis 10.", "Gerade und prim verwechselt; 4 hat die Teiler 1, 2, 4", not prim(4)),
     ("Ja, die 2 und die 4.", "Die 4 für eine Primzahl gehalten; sie hat 3 Teiler", len(teiler(4)) == 3)],
    "Eine Primzahl hat genau zwei Teiler. Die 2 hat die Teiler 1 und 2, sie ist eine Primzahl. "
    "Jede andere gerade Zahl hat außer 1 und sich selbst noch den Teiler 2, also mindestens drei Teiler. Die 2 ist die einzige gerade Primzahl.",
    [n for n in range(2, 500, 2) if prim(n)] == [2]), regel=BS, lehrplan=LP, idee="einzige_gerade_primzahl", bauplan="f", schema=False, alt=None,
    bestand="themen primzahl (Erklärung) „Eine Primzahl hat genau zwei Teiler: 1 und sich selbst“",
    unterschied="Dort wird die Bedeutung erklärt; hier muss man sie auf alle geraden Zahlen anwenden und die eine Ausnahme sehen. Warum kein Schema: Keine Zahl zu prüfen, ein allgemeines Urteil.")
neu(T, "primzahl", "sicherung", "mehrschritt", Z(
    "Wie viele Primzahlen gibt es unter den Zahlen 1, 2, 3, …, 30?",
    10, "10", lambda: sum(1 for n in range(1, 31) if prim(n)),
    "Die Primzahlen bis 30 sind 2, 3, 5, 7, 11, 13, 17, 19, 23 und 29. Die 1 hat nur einen Teiler und ist keine Primzahl. "
    "Die anderen Zahlen haben mehr als zwei Teiler, zum Beispiel 9 = 3 · 3, 15 = 3 · 5 und 27 = 3 · 9. Es sind 10 Primzahlen.",
    [(11, "Die 1 mitgezählt", "10 + 1"),
     (9, "Die 2 weggelassen, weil sie gerade ist", "10 - 1"),
     (15, "Alle ungeraden Zahlen bis 30 gezählt", "15")]),
    form="verfahren_waehlen", regel=BS, lehrplan=LP, idee="primzahlen_bis_30", bauplan="d", schema=True, alt=None,
    bestand="themen primzahl „Ist … eine Primzahl?“ (einzelne Zahlen)",
    unterschied="Geübtes Prüfen für alle Zahlen bis 20. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "primzahl", "sicherung", "begruenden", W(
    "Zwei Primzahlen werden malgenommen. Kann das Ergebnis wieder eine Primzahl sein?",
    "Nie: Auch die beiden Primzahlen sind Teiler des Ergebnisses.",
    [("Immer: Primzahl mal Primzahl ergibt wieder eine Primzahl.", "Gedacht, die Eigenschaft bleibe beim Malnehmen erhalten; 2 · 3 = 6 hat 4 Teiler", not prim(6)),
     ("Manchmal: Bei 2 und 3 nicht, bei 1 und 7 schon.", "Die 1 für eine Primzahl gehalten; sie ist keine", not prim(1)),
     ("Bloß dann, wenn eine der beiden Zahlen die 2 ist.", "Gedacht, die 2 sei eine Ausnahme; 2 · 5 = 10 ist keine Primzahl", not prim(10))],
    "Werden zwei Primzahlen malgenommen, zum Beispiel 3 · 5 = 15, dann sind 3 und 5 Teiler des Ergebnisses. Dazu kommen 1 und das Ergebnis selbst. "
    "Das sind mehr als zwei Teiler, also ist das Ergebnis keine Primzahl. Das gilt für jedes Paar, auch für 2 · 2 = 4 (Teiler 1, 2, 4).",
    not any(prim(p * q) for p in range(2, 60) for q in range(2, 60) if prim(p) and prim(q))),
    regel=BS, lehrplan=LP, idee="produkt_zweier_primzahlen", bauplan="f", schema=False, alt=None,
    bestand="themen primzahl „Stimmt die Aussage? …“; primfaktoren (Erklärung) „jede Zahl über 1 besteht aus Primzahlen“",
    unterschied="Dort einzelne Zahlen; hier ein allgemeines Urteil über alle Produkte zweier Primzahlen, mit dem Ablenker „1 ist prim“. Warum kein Schema: Begründung über die Teiler, keine Rechnung.")
