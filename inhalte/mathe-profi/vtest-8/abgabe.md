# Abgabe vtest-8 (Runde 8, VT8-001 bis VT8-110) für die Gegenprüfung

Branch `schreiber-vtest-8-brueche` (Basis `origin/lernen-app`). Nichts eingespielt, keine App-Änderung. Quellen und Werkzeuge in `bau/` (bauen.py, e_brueche.py, e_dezimal.py, werte_*.py, gegenrechnung.py, blind_pakete.py, blind_auswerten.py).

## Themen (Klasse 6, Gymnasium Bayern, Lernbereich M6 1)

| Datei | Kennungen | Einheit | Lernziele | Aufgaben (test/korrektur/sicherung) |
|---|---|---|---|---|
| bruch.brueche.json | VT8-001..070 | 9 | 14 (je Etappe eines) | 70 (14/28/28) |
| bruch.dezimal.json | VT8-071..110 | 10 | 8 (je Etappe eines) | 40 (8/16/16) |

## Lernziele und Aufgaben (Reihenfolge je Lernziel: Test, 2 Korrektur, 2 Sicherung)

| Thema | Lernziel (= Etappe) | Kennungen | Rollen (Antworttyp, Form/Typ) |
|---|---|---|---|
| bruch.brueche | bruchteil_von | VT8-001..VT8-005 | 001 test. (luecken, umkehren), 002 korr. (luecken, fehler_detektiv), 003 korr. (auswahl, begruenden), 004 sich. (luecken, anwenden), 005 sich. (zahl, parameter) |
| bruch.brueche | anteil_bestimmen | VT8-006..VT8-010 | 006 test. (luecken, anwenden), 007 korr. (luecken, fehler_detektiv), 008 korr. (auswahl, begruenden), 009 sich. (zahl, umkehren), 010 sich. (luecken, bruecke) |
| bruch.brueche | ganzes_bestimmen | VT8-011..VT8-015 | 011 test. (luecken, rueckwaerts), 012 korr. (luecken, fehler_detektiv), 013 korr. (auswahl, begruenden), 014 sich. (zahl, anwenden), 015 sich. (zahl, verfahren_waehlen) |
| bruch.brueche | erweitern | VT8-016..VT8-020 | 016 test. (luecken, rueckwaerts), 017 korr. (luecken, fehler_detektiv), 018 korr. (auswahl, begruenden), 019 sich. (zahl, anwenden), 020 sich. (luecken, bruecke) |
| bruch.brueche | ggt | VT8-021..VT8-025 | 021 test. (luecken, umkehren), 022 korr. (luecken, fehler_detektiv), 023 korr. (auswahl, begruenden), 024 sich. (luecken, anwenden), 025 sich. (zahl, anwenden) |
| bruch.brueche | kuerzen | VT8-026..VT8-030 | 026 test. (luecken, rueckwaerts), 027 korr. (luecken, fehler_detektiv), 028 korr. (auswahl, begruenden), 029 sich. (luecken, zwei_wege), 030 sich. (zahl, darstellung) |
| bruch.brueche | verhaeltnis_kuerzen | VT8-031..VT8-035 | 031 test. (luecken, anwenden), 032 korr. (luecken, fehler_detektiv), 033 korr. (auswahl, begruenden), 034 sich. (zahl, umkehren), 035 sich. (luecken, parameter) |
| bruch.brueche | gleichwertig | VT8-036..VT8-040 | 036 test. (luecken, anwenden), 037 korr. (luecken, fehler_detektiv), 038 korr. (auswahl, begruenden), 039 sich. (luecken, anwenden), 040 sich. (zahl, parameter) |
| bruch.brueche | gemischte_zahlen | VT8-041..VT8-045 | 041 test. (luecken, bruecke), 042 korr. (luecken, fehler_detektiv), 043 korr. (auswahl, begruenden), 044 sich. (luecken, bruecke), 045 sich. (zahl, anwenden) |
| bruch.brueche | kgv | VT8-046..VT8-050 | 046 test. (luecken, umkehren), 047 korr. (luecken, fehler_detektiv), 048 korr. (auswahl, begruenden), 049 sich. (zahl, umkehren), 050 sich. (zahl, transfer) |
| bruch.brueche | vergleichen | VT8-051..VT8-055 | 051 test. (luecken, anwenden), 052 korr. (luecken, fehler_detektiv), 053 korr. (auswahl, begruenden), 054 sich. (luecken, zwei_wege), 055 sich. (auswahl, transfer) |
| bruch.brueche | zahlenstrahl | VT8-056..VT8-060 | 056 test. (luecken, umkehren), 057 korr. (luecken, fehler_detektiv), 058 korr. (auswahl, begruenden), 059 sich. (luecken, anwenden), 060 sich. (zahl, anwenden) |
| bruch.brueche | zahlbereiche | VT8-061..VT8-065 | 061 test. (luecken, anwenden), 062 korr. (luecken, fehler_detektiv), 063 korr. (auswahl, begruenden), 064 sich. (zahl, umkehren), 065 sich. (luecken, anwenden) |
| bruch.brueche | verstehen | VT8-066..VT8-070 | 066 test. (luecken, bruecke), 067 korr. (luecken, fehler_detektiv), 068 korr. (auswahl, begruenden), 069 sich. (auswahl, begruenden), 070 sich. (luecken, anwenden) |
| bruch.dezimal | stellenwerte | VT8-071..VT8-075 | 071 test. (luecken, anwenden), 072 korr. (luecken, fehler_detektiv), 073 korr. (auswahl, begruenden), 074 sich. (zahl, umkehren), 075 sich. (luecken, bruecke) |
| bruch.dezimal | vergleichen_ordnen | VT8-076..VT8-080 | 076 test. (luecken, anwenden), 077 korr. (luecken, fehler_detektiv), 078 korr. (auswahl, begruenden), 079 sich. (zahl, umkehren), 080 sich. (zahl, transfer) |
| bruch.dezimal | runden | VT8-081..VT8-085 | 081 test. (zahl, rueckwaerts), 082 korr. (luecken, fehler_detektiv), 083 korr. (auswahl, begruenden), 084 sich. (zahl, umkehren), 085 sich. (zahl, transfer) |
| bruch.dezimal | bruch_zu_dezimal | VT8-086..VT8-090 | 086 test. (luecken, rueckwaerts), 087 korr. (luecken, fehler_detektiv), 088 korr. (auswahl, begruenden), 089 sich. (luecken, bruecke), 090 sich. (zahl, anwenden) |
| bruch.dezimal | dezimal_zu_bruch | VT8-091..VT8-095 | 091 test. (luecken, umkehren), 092 korr. (luecken, fehler_detektiv), 093 korr. (auswahl, begruenden), 094 sich. (luecken, anwenden), 095 sich. (zahl, anwenden) |
| bruch.dezimal | merkwerte | VT8-096..VT8-100 | 096 test. (luecken, umkehren), 097 korr. (luecken, fehler_detektiv), 098 korr. (auswahl, begruenden), 099 sich. (zahl, umkehren), 100 sich. (luecken, bruecke) |
| bruch.dezimal | periodisch | VT8-101..VT8-105 | 101 test. (luecken, anwenden), 102 korr. (luecken, fehler_detektiv), 103 korr. (auswahl, begruenden), 104 sich. (zahl, umkehren), 105 sich. (zahl, anwenden) |
| bruch.dezimal | verstehen | VT8-106..VT8-110 | 106 test. (luecken, bruecke), 107 korr. (auswahl, begruenden), 108 korr. (luecken, fehler_detektiv), 109 sich. (zahl, umkehren), 110 sich. (auswahl, begruenden) |

## md5 (Stand dieser Abgabe)

- bruch.brueche.json `6e3583b75478aae55b48b8fd024f5ad0`
- bruch.dezimal.json `f9dd5c8ba384100e09548bf9fe806c1a`

## Werkzeuge

- bauen.py: feste Prüfungen ok (110 Aufgaben). gegenrechnung.py: 110 Aufgaben, 0 Abweichungen. `tools/vtest_pruefen.py --runde 1a/1b/2/3/4/5/8`: ohne Fehler (Runde 8: 5 Hinweise, siehe unten). `pruefen-aufgabentexte.py vtest-8`: 0 auffällig.
- Blindpakete: `bau/blind/paket-bruch.brueche.md`, `bau/blind/paket-bruch.dezimal.md` (Lauf 1, gelesen); `bau/blind/paket-bruch.brueche-2.md`, `bau/blind/paket-bruch.dezimal-2.md` (nur die 24 geänderten Aufgaben, noch nicht gelesen).
- Änderung gemeinsamer Dateien: nur `inhalte/mathe-profi/vtest-1/auswahl.json` (Runde 8, Einheiten 9 und 10 als Ergänzungsrunde). `tools/vtest_pruefen.py` unverändert. `bau/gegenrechnung.py` (diese Runde) beachtet das Feld `runden` mit eigener Rundung.

## Blindlauf 1 (zwei Leser) und Nachbesserung

Ergebnis: 107 von 110 wie Soll (bruch.dezimal 40/40, bruch.brueche 67/70). Abweichungen: VT8-020 (Feldreihenfolge), VT8-037 (Leser wählte Zeile 1), VT8-058 (Strahlende unklar). Geändert wurden 24 Aufgaben (Bruchwerte der Aufgaben, die nicht aufgeführt sind, sind unverändert, auch die Optionsplätze):
- 020: Felder benannt ("Nenner von Bruch 2: □ ...").
- 037: Zeile 1 ist nur noch "20 - 4 = 16", der Fehler steht eindeutig in Zeile 2.
- 058: neue Behauptung (Strahl von 0 bis 2 in Vierteln, "7/4 liegt zwischen 0 und 1").
- 024, 064, 066 und 084: "zwischen" ersetzt durch "größer als ... und kleiner als ...".
- 046: neu als Rückschluss (Rad A 5 Umdrehungen, Rad B 4 Umdrehungen: Zähne bestimmen); "gegenüber" entfällt.
- 005: Frage nach dem Unterschied präzisiert. 001: neuer Test (Zähler aus dem Ergebnis, dazu Rest); der alte Test (Karten, Rest für Lea klar formuliert) ist jetzt VT8-004.
- 063: Frage "Wie ist es richtig?", Option B "Es stimmt so". 040: einfacher Text.
- Tests zu Rückschlüssen umgebaut: 021 (zweite Packung und Kekse je Tüte aus dem ggT, der alte Test ist jetzt VT8-024), 056 (Strich und Bruch verbinden, der alte Test ist jetzt VT8-059), 091 (Zahl aus der Mitte, der alte Test ist jetzt VT8-094), 096 (Preis aus dem Bruchteil). Wegen der Typregel (höchstens drei gleiche Antworttypen) wurden dafür VT8-025, 060 und 095 auf Zahl-Antworten umgestellt; die ersetzten Aufgaben entfallen.
- 006/010: "Kürze so weit es geht" ersetzt durch eine Erklärung im Text ("so einfach wie möglich, Zähler und Nenner durch dieselbe Zahl teilen, bis es nicht mehr geht").
- 081 und 084: Feld `runden` gesetzt (3 bzw. 0); der Werkzeug-Hinweis ist weg.
- Geprüft und unverändert: 099 (die Merkwerte-Karte nennt 0,25 = 25 % = 1/4), 101 (Rest-Verfahren steht in der Periodisch-Karte), 109 (Primfaktor-Regel steht in der Periodisch-Karte).

## Offene Zweifel

- Hinweise der Prüfung (3, alle falscher Alarm): VT8-087 und VT8-102 (Zeilen-Rechenketten der Zeilen vor dem Fehler werden vom Werkzeug falsch gelesen: „20 · 5 = 100“ bzw. Division mit Rest; beide Zeilen stimmen).
- Tests, bei denen ich nicht sicher bin, ob sie schwer genug sind: VT8-016/026/036 (Rückschluss, aber nur eine Umkehrung), VT8-061 (Ordnen negativer Brüche). Neu mit Rückschluss: 001, 021, 046, 056, 091, 096.
- Lernkarten-Treue: VT8-016 und 026 verlangen die Umkehrung des Erweiterns/Kürzens (Teilen bzw. Malnehmen durch die Kürzungszahl); VT8-099 setzt voraus, dass 25 % = 1/4 genutzt wird (Merkwerte-Karte); VT8-101 verlangt das Teilen mit Rest wie in der Periodisch-Karte (Rest wiederholt sich); VT8-109 nutzt die Primfaktor-Regel der Periodisch-Karte.
- Alle Verstehens-Aufgaben sind ohne Bild bis auf Tabellen (`f.grafik`, typ tabelle). Zahlenstrahl und Stellenwerttafeln stehen als Text beziehungsweise Tabelle.
Auswahl-Aufgaben: Plätze der richtigen Option gleichmäßig, richtige Option selten die längste.
