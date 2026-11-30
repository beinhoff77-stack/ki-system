T = "zahlen.teilbarkeit"
BS = "id.zahlen.bausteine"
LP = "M5 3"
# Welle 2 (30.11.), Kind 1: Verstehens-Aufgaben zu zahlen.teilbarkeit, je Lernziel 1 Test, 2 Korrektur, 2 Sicherung.
# Gewählt (bericht-welle2-zahlen.teilbarkeit.md): teiler, endziffer, quersumme, primzahl (Muster VRVVRVR nach rollend-einheiten „lz“; Urteil 1273).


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
    "Beim Sportfest werden 48 Kinder auf Mannschaften verteilt. Alle Mannschaften sind gleich groß und haben mindestens 2, aber höchstens 10 Kinder. Wie viele verschiedene Mannschaftsgrößen sind möglich?",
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
     ("Das kann man nicht sagen: Die Endziffer allein reicht nicht, man muss teilen.", "Der Endziffer nicht getraut; für 2 entscheidet sie sofort", None)],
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
# ═════════ quersumme ═════════ (Kennungen VT1A-141 bis 145, siehe KENNUNG_START in bauen.py)
neu(T, "quersumme", "test", "rueckwaerts", Z(
    "In der Zahl 5 □34 fehlt die Hunderterziffer. Die Zahl soll durch 3 teilbar sein. Wie viele der Ziffern 0, 1, 2, …, 9 passen in das Kästchen?",
    4, "4", lambda: sum(1 for z in range(10) if (5034 + 100 * z) % 3 == 0),
    "Die bekannten Ziffern ergeben 5 + 3 + 4 = 12. Mit der fehlenden Ziffer muss die Quersumme durch 3 teilbar sein: 12, 15, 18 oder 21. "
    "Also passen 0, 3, 6 und 9, das sind 4 Ziffern. Zum Beispiel 5 334: Quersumme 15.",
    [(3, "Die 0 vergessen; auch mit der Ziffer 0 ist die Quersumme durch drei teilbar", "4 - 1"),
     (1, "Nur eine passende Ziffer gesucht und dann aufgehört", "1"),
     (10, "Gedacht, die Hunderterziffer spiele keine Rolle, weil nur die Endziffer zählt", "10")]),
    regel=BS, lehrplan=LP, idee="fehlende_ziffer_drei", bauplan="c", schema=False, alt=None,
    bestand="themen quersumme (Erklärung) „Quersumme: 4 + 2 + 5 + 1 = 12 …“; „Ist … durch 3 teilbar?“",
    unterschied="Dort wird eine fertige Zahl geprüft; hier rückwärts gezählt, welche Ziffern die Regel erfüllen (vier Lösungen, die 0 ist leicht zu vergessen), und ein Ablenker verwechselt mit der Endziffer-Regel. Warum kein Schema: Umkehrung der Regel mit Abzählen aller Fälle.")
neu(T, "quersumme", "korrektur", "umkehr", Z(
    "Ein Kind sagt: „Ist die Quersumme einer Zahl durch 4 teilbar, dann ist auch die Zahl durch 4 teilbar.“ Welche ist die kleinste dreistellige Zahl, die zeigt, dass das falsch ist?",
    103, "103", lambda: next(n for n in range(100, 1000) if sum(map(int, str(n))) % 4 == 0 and n % 4 != 0),
    "Gesucht ist eine Zahl, deren Quersumme durch 4 teilbar ist, die selbst aber nicht durch 4 teilbar ist. 100, 101, 102 haben die Quersummen 1, 2, 3. "
    "103 hat die Quersumme 4, aber 103 : 4 = 25 Rest 3. Die Regel mit der Quersumme gilt für 3, nicht für 4.",
    [(112, "Eine Zahl mit Quersumme 4 genommen, die durch 4 teilbar ist; bei ihr stimmt der Satz des Kindes zufällig", "112"),
     (13, "Eine zweistellige Zahl genannt statt einer dreistelligen", "13")]),
    regel=BS, lehrplan=LP, idee="regel_nur_fuer_drei", bauplan="b", schema=False, alt=None,
    bestand="themen quersumme (Fehlerbild) „13 hat die Quersumme 4, ist aber nicht durch 4 teilbar“",
    unterschied="Dort ist das Gegenbeispiel genannt; hier muss das kleinste dreistellige Gegenbeispiel selbst gefunden werden, und ein Ablenker ist eine Zahl, bei der der falsche Satz zufällig stimmt. Warum kein Schema: Kein geübtes Verfahren, man sucht ein Gegenbeispiel.")
neu(T, "quersumme", "korrektur", "umkehr", W(
    "Ein Kind sagt: „6 078 ist nicht durch 3 teilbar, weil die Endziffer 8 nicht durch 3 teilbar ist.“ Welche Antwort stimmt?",
    "6 078 ist durch 3 teilbar: Die Quersumme 21 ist durch 3 teilbar.",
    [("6 078 ist nicht durch 3 teilbar: Die Endziffer 8 ist nicht durch 3 teilbar.", "Wie das Kind die Endziffer-Regel (für 2, 5, 10) auf 3 übertragen", 6078 % 3 == 0),
     ("6 078 ist nicht durch 3 teilbar: Die Quersumme 21 ist ungerade.", "Gerade und durch 3 teilbar verwechselt; 21 = 3 · 7", 21 % 3 == 0),
     ("6 078 ist nicht durch 3 teilbar: Die erste Ziffer 6 ist gerade.", "Auf die erste Ziffer geschaut und gerade mit durch 3 teilbar verwechselt", 6078 % 3 == 0)],
    "Für 3 zählt die Quersumme, nicht die Endziffer: 6 + 0 + 7 + 8 = 21. 21 ist durch 3 teilbar, also ist auch 6 078 durch 3 teilbar (6 078 : 3 = 2 026). "
    "Die Endziffer-Regel gilt für 2, 5 und 10. Die erste Ziffer entscheidet nichts.",
    6078 % 3 == 0 and 6 + 0 + 7 + 8 == 21, lage=2), regel=BS, lehrplan=LP, idee="quersumme_statt_endziffer", bauplan="b", schema=False, alt=None,
    bestand="themen quersumme (Erklärung) „Ist die Quersumme durch 3 teilbar, dann auch die Zahl“; endziffer „Schau nur auf die Endziffer“",
    unterschied="Dort je eine Regel für sich; hier überträgt ein Kind die Endziffer-Regel auf 3, und die Optionen trennen richtige und falsche Begründungen. Warum kein Schema: Gefragt ist die passende Begründung, nicht nur das Ergebnis. Ersetzt die erste Fassung „Quersumme 17“ (setzte gleiche Reste voraus, Blindlesung).")
neu(T, "quersumme", "sicherung", "einkleidung", W(
    "Vier Klassen bekommen Bonbons: 2 581, 7 314, 3 334 und 6 662 Stück. Jede Klasse soll ihre Bonbons ohne Rest auf 3 Gruppen verteilen. Bei welcher Menge geht das?",
    "7 314",
    [("2 581", "Quersumme 16, nicht durch 3 teilbar; vielleicht wegen der ungeraden Endziffer gewählt", 2581 % 3 != 0),
     ("3 334", "Wegen der vielen Dreien gewählt; die Quersumme 13 ist nicht durch 3 teilbar", 3334 % 3 != 0),
     ("6 662", "Wegen der Sechsen gewählt; die Quersumme 20 ist nicht durch 3 teilbar", 6662 % 3 != 0)],
    "Prüfe die Quersummen: 2 + 5 + 8 + 1 = 16, 7 + 3 + 1 + 4 = 15, 3 + 3 + 3 + 4 = 13, 6 + 6 + 6 + 2 = 20. "
    "Nur 15 ist durch 3 teilbar. Also lassen sich nur die 7 314 Bonbons ohne Rest verteilen: 2 438 je Gruppe.",
    7314 % 3 == 0), regel=BS, lehrplan=LP, idee="quersumme_anwenden", bauplan="g", schema=True, alt=None,
    bestand="themen quersumme (Erklärung) „4 251 Bonbons für 3 Klassen“",
    unterschied="Gleiche Leistung wie die Erklärung, für vier Mengen. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "quersumme", "sicherung", "begruenden", W(
    "Die Ziffern einer Zahl werden in eine andere Reihenfolge gebracht, zum Beispiel wird aus 4 125 die Zahl 5 214. Was gilt für die Teilbarkeit durch 3?",
    "Sie bleibt gleich, denn die Quersumme bleibt dieselbe.",
    [("Sie kann sich ändern, denn die neue Zahl ist größer.", "Gedacht, die Größe entscheide; die Quersumme ist bei beiden 12", 4125 % 3 == 5214 % 3 == 0),
     ("Sie hängt von der Endziffer ab, denn die Endziffer ändert sich.", "Die Regel für 3 mit der Endziffer-Regel verwechselt", 4125 % 3 == 5214 % 3),
     ("Sie ändert sich, denn die Quersumme wird größer.", "Falsch zusammengezählt; die Quersumme bleibt bei beiden 12", 4 + 1 + 2 + 5 == 5 + 2 + 1 + 4)],
    "Die Quersumme zählt alle Ziffern zusammen, die Reihenfolge spielt dabei keine Rolle: 4 + 1 + 2 + 5 = 5 + 2 + 1 + 4 = 12. "
    "Weil die Teilbarkeit durch 3 nur von der Quersumme abhängt, bleibt sie beim Umstellen der Ziffern gleich.",
    all(int("".join(p)) % 3 == 4125 % 3 for p in __import__("itertools").permutations("4125"))), regel=BS, lehrplan=LP, idee="ziffern_umstellen", bauplan="e", schema=False, alt=None,
    bestand="themen quersumme (Erklärung) „Ist die Quersumme durch 3 teilbar, dann auch die Zahl“",
    unterschied="Dort wird die Regel an einer Zahl angewendet; hier wird begründet, warum sie beim Umstellen der Ziffern gleich bleibt (Invarianz). Warum kein Schema: Allgemeines Urteil, kein Prüfen einer Zahl.")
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
