# Vorrat (nicht Teil der Runde): 5 Aufgaben zu zahlen.teilbarkeit/neunerregel, früher VT1A-131 bis VT1A-135 (die Kennungen bleiben gesperrt).
# Gestrichen nach Urteil 1273: neunerregel ist in inhalte/themen/zahlen.teilbarkeit.json eine Vertiefung (lernziele_vertiefung) und bekommt keinen
# verpflichtenden Test. Ersatz: quersumme (VT1A-141 bis 145). Format wie th_zahlen_teilbarkeit.py; gegengerechnet und blind gelöst im Stand vom 30.11.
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
