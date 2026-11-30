# Vorrat (nicht Teil der Runde): 5 Aufgaben zu zahlen.teilbarkeit/primfaktoren, geschrieben am 30.11. in Welle 2.
# Gestrichen, weil die Auswahl teiler, endziffer, primzahl, primfaktoren nach rollend-einheiten („lz“: … neunerregel, primzahl, primfaktoren)
# zwei R nebeneinander ergibt; statt primfaktoren ist neunerregel gewählt. Format wie th_zahlen_teilbarkeit.py (braucht dessen teiler/prim).
# Geprüft nur bis zur Bauart (bauen.py-Lauf vor der Streichung), nicht gegengerechnet, nicht blind gelöst.
# ═════════ primfaktoren ═════════
neu(T, "primfaktoren", "test", "transfer", Z(
    "Gesucht sind alle Zahlen zwischen 50 und 100, in deren Primfaktorzerlegung genau die Primzahlen 2 und 3 vorkommen, jede mindestens einmal, aber keine andere. Wie viele solche Zahlen gibt es?",
    3, "3", lambda: sum(1 for n in range(51, 100) if n % 2 == 0 and n % 3 == 0 and all(not prim(p) or p in (2, 3) for p in teiler(n))),
    "Solche Zahlen sind Produkte aus Zweiern und Dreiern, mit mindestens einer 2 und einer 3. Zwischen 50 und 100 liegen "
    "54 = 2 · 3 · 3 · 3, 72 = 2 · 2 · 2 · 3 · 3 und 96 = 2 · 2 · 2 · 2 · 2 · 3. 64 = 2 · 2 · 2 · 2 · 2 · 2 hat keine 3, 81 = 3 · 3 · 3 · 3 keine 2. Es sind 3 Zahlen.",
    [(4, "Eine Zahl mitgezählt, in der nur Zweier oder nur Dreier vorkommen", "3 + 1"),
     (5, "Zwei Zahlen mitgezählt, in denen nur Zweier oder nur Dreier vorkommen", "3 + 2")]),
    regel=BS, lehrplan=LP, idee="zahlen_aus_bausteinen_bauen", bauplan="e", schema=False, alt=None,
    bestand="themen primfaktoren „Zerlege … in Primfaktoren“",
    unterschied="Dort wird eine Zahl zerlegt; hier umgekehrt aus vorgegebenen Bausteinen Zahlen gebaut und gezählt, mit der Bedingung „beide kommen vor“. Warum kein Schema: Kein Zerlegen gefragt, die Bausteine müssen selbst kombiniert werden.")
neu(T, "primfaktoren", "korrektur", "darstellung", W(
    "Vier Kinder haben 84 als Malaufgabe geschrieben. Welche Schreibweise ist eine Primfaktorzerlegung?",
    "2 · 2 · 3 · 7",
    [("4 · 3 · 7", "4 ist keine Primzahl, sie lässt sich weiter in 2 · 2 zerlegen", not prim(4)),
     ("2 · 42", "42 ist keine Primzahl, die Zerlegung ist nicht fertig", not prim(42)),
     ("2 · 3 · 14", "14 ist keine Primzahl, sie lässt sich weiter in 2 · 7 zerlegen", not prim(14))],
    "In einer Primfaktorzerlegung sind alle Faktoren Primzahlen. Alle vier Schreibweisen ergeben 84, aber 4, 42 und 14 sind keine Primzahlen. "
    "84 : 2 = 42, 42 : 2 = 21, 21 : 3 = 7, 7 : 7 = 1. Also 84 = 2 · 2 · 3 · 7.",
    2 * 2 * 3 * 7 == 84 and all(prim(p) for p in (2, 3, 7))), regel=BS, lehrplan=LP, idee="nicht_fertig_zerlegt", bauplan="b", schema=False, alt=None,
    bestand="themen primfaktoren (Fehlerbild) „60 = 4 · 15 ist keine Primfaktorzerlegung“",
    unterschied="Dort ein falsches Beispiel erklärt; hier aus vier Schreibweisen, die alle 84 ergeben, die vollständige gewählt; jeder Ablenker bleibt an einer anderen Stelle stehen. Warum kein Schema: Ausrechnen hilft nicht, alle ergeben 84.")
neu(T, "primfaktoren", "korrektur", "umkehr", Z(
    "Die Primfaktorzerlegung einer Zahl ist 2 · 3 · 3 · 5 · 7. Die Zahl wird durch 15 geteilt. Welche Zahl kommt heraus?",
    42, "2 * 3 * 7", lambda: (2 * 3 * 3 * 5 * 7) // 15,
    "15 = 3 · 5. Durch 15 teilen heißt: einen Faktor 3 und den Faktor 5 wegnehmen. "
    "Übrig bleiben 2 · 3 · 7 = 42. Probe: 2 · 3 · 3 · 5 · 7 = 630 und 630 : 15 = 42.",
    [(14, "Beide Dreier weggenommen statt nur einen: 2 · 7", "2 * 7"),
     (126, "Nur die 5 weggenommen: 2 · 3 · 3 · 7", "2 * 3 * 3 * 7")]),
    form="umkehren", regel=BS, lehrplan=LP, idee="teilen_heisst_bausteine_weg", bauplan="d", schema=False, alt=None,
    bestand="themen primfaktoren (Erklärung) „60 : 2 = 30 …“",
    unterschied="Dort wird zerlegt; hier wird mit der Zerlegung gerechnet: Teilen heißt Bausteine wegnehmen, ohne die Zahl auszurechnen. Warum kein Schema: Der direkte Weg ist die Einsicht in die Bausteine.")
neu(T, "primfaktoren", "sicherung", "mehrschritt", Z(
    "Zerlege 90 in Primfaktoren. Wie viele Primfaktoren stehen in der Zerlegung, wenn gleiche mitgezählt werden?",
    4, "4", lambda: (lambda n: sum(1 for p in range(2, n + 1) if prim(p) for k in range(1, 8) if n % p ** k == 0))(90),
    "90 : 2 = 45. 45 : 3 = 15. 15 : 3 = 5. 5 : 5 = 1. "
    "Also 90 = 2 · 3 · 3 · 5, das sind 4 Primfaktoren, die 3 doppelt gezählt.",
    [(3, "Gleiche Primfaktoren nur einmal gezählt", "4 - 1"),
     (2, "Nach dem ersten Zerlegen in zwei Faktoren aufgehört, die keine Primzahlen sind", "2")]),
    form="verfahren_waehlen", regel=BS, lehrplan=LP, idee="primfaktoren_zaehlen", bauplan="d", schema=True, alt=None,
    bestand="themen primfaktoren „Zerlege … in Primfaktoren“",
    unterschied="Geübtes Zerlegen, gefragt ist die Zahl der Faktoren. Ich zähle sie als die eine Schema-Aufgabe des Lernziels.")
neu(T, "primfaktoren", "sicherung", "begruenden", W(
    "Ben und Mia zerlegen 36 in Primfaktoren. Ben teilt zuerst durch 2, Mia zuerst durch 3. Was stimmt über ihre Ergebnisse?",
    "Sie bekommen dieselben Primfaktoren in anderer Reihenfolge.",
    [("Mia muss neu anfangen: Man beginnt mit der kleinsten Primzahl.", "Die Regel der Karte ist ein bequemer Weg, keine Pflicht; das Ergebnis ist dasselbe", None),
     ("Ben bekommt mehr Zweier als Mia.", "Gedacht, wer mit 2 anfängt, findet mehr Zweier; beide finden zwei Zweier", None),
     ("Sie bekommen verschiedene Primfaktoren, je nach Anfang.", "Gedacht, die Zerlegung hänge vom Anfang ab; 36 = 2 · 2 · 3 · 3 auf jedem Weg", None)],
    "Ben: 36 : 2 = 18, 18 : 2 = 9, 9 : 3 = 3, 3 : 3 = 1, also 2 · 2 · 3 · 3. Mia: 36 : 3 = 12, 12 : 3 = 4, 4 : 2 = 2, 2 : 2 = 1, also 3 · 3 · 2 · 2. "
    "Es sind dieselben vier Primfaktoren, nur anders geordnet.",
    sorted([2, 2, 3, 3]) == sorted([3, 3, 2, 2])), regel=BS, lehrplan=LP, idee="zerlegung_eindeutig", bauplan="a", schema=False, alt=None,
    bestand="themen primfaktoren (Erklärung) „Teile immer durch die kleinste passende Primzahl“",
    unterschied="Dort ein Weg vorgeschrieben; hier zwei Wege verglichen, die Einsicht ist, dass die Bausteine dieselben bleiben. Warum kein Schema: Gefragt ist das Urteil über zwei Wege.")
