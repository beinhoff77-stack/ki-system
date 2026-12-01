# Postfach schreiber-kl7-luecken

## 2026-12-02 – FERTIG: drei neue Etappen für belegte Lücken RS Kl. 7 (nichts eingespielt)

| Thema (Teil) | Etappe | Stelle | Lehrplan | Aufgaben |
|---|---|---|---|---|
| 46 abbildungen.kongruenz (Teil 2 „Verschieben und Vektoren“) | verketten „Verschiebungen hintereinander“ | nach vektor_koordinaten | RS M7 2.4 (I und II/III), Gym: kein Punkt (Kür) | 18 Ü (4/6/8), 2 Knobel, 1 T, 3 K, 6 S |
| 46 abbildungen.kongruenz (Teil 2) | mittelpunkt „Mittelpunkt einer Strecke“ | nach verketten | RS M7 2.4 (I und II/III), Gym: kein Punkt (Kür) | dto. |
| 44 geometrie.konstruktion (Teil 1 „Dreiecke konstruieren, Kongruenz“) | seite_winkel „Größere Seite, größerer Winkel“ | nach konstruierbar | RS M7 3.1 (I; II/III Kl. 8), Gym: nicht ausdrücklich (nur mittelbar SsW, M7 5) | dto. |

- Generator-Abschnitt LUECKEN-KL7-RS (Werkzeug `inhalte/generatoren/_luecken_kl7_rs.py`), alte Karten/Aufgaben Zeichen für Zeichen gleich, neue Aufgaben hinten (Register-Schlüssel kongruenz #405–464, konstruktion #244–273).
- Bewertung in der Datei: lernziele_vertiefung (wie die LK-Karten); Pflicht je Schulart über zuordnung.etappen: Vorschlag verketten/mittelpunkt wie vektor_koordinaten (Einträge 871 rs_I, 909 rs_II_III), seite_winkel wie konstruierbar (876 rs_I, 953 rs_II_III Kl. 8).
- Kann-Sätze in inhalte/kann, Regelbezug (2 Festlegungen, seite_winkel automatisch), Fehlbilder in inhalte/plan/luecken-kl7-rs-fehlbilder.json (185, nachgerechnet; nach der Nachbesserung 187 – Stand für das Paket KL7-L; DB-Weg: tools/kl7l_sql.py).
- Einspielen: offen – 44 und 46 sind geteilt (TL-S); lk_einspiel_2211 bricht danach ab. Wege siehe Bericht an den Projektleiter.

## 2026-12-02 – Nachbesserung nach Blindlösung (89/90)
Karten: mittelpunkt +Schritt „Endpunkt rückwärts“, verketten +Schritt „rückwärts w = Gesamt − v“, seite_winkel +Schritt „Winkel über 90° ist der größte“.
Aufgaben geändert: KL7L-014 (Erinnerung Parallelogramm), 020 (Knobel ohne Gleichungssystem), 069, 073 (Erinnerung Dreiecksungleichung), 076, 079. Pfeile/Winkel-Format gegen lernen.js geprüft (Pfeil = Start/Ende, Winkel = Scheitel zuerst).

## 2026-12-02 – Nachtrag (helfer-kl7-l, Gegenprüfung 1339)
- Fehlbilder: 187 (nicht 185) – so im Einspiel-Paket KL7-L (tools/tests/aus/kl7l_einspielen.sql).
- Grammatik in Lösungswegen von seite_winkel berichtigt: „Die längste/kürzeste Seite ist …“ (statt „längsten/kürzesten“), „Dem größten Winkel α …“
  (Generator `_luecken_kl7_rs.py`, 7 Lösungswege in geometrie.konstruktion; Register neu, Hashes neu). Alte Aufgaben unverändert.
- Regel-Link: Die 30 Aufgaben von seite_winkel bekommen in der Datenbank KEINE Aufgaben-Regel (id.geometrie.deckungsgleich passt fachlich nicht zur
  Seiten-Winkel-Beziehung). Die Karten-Zuordnung in regelbezug-lernkarten.json kommt dort automatisch aus dem Thema („quelle: thema“) und lässt sich mit
  einer Festlegung nicht abschalten – offen für die Regelbezug-Redaktion (Werkzeug-Ausnahme oder passende Idee).
- OFFENE ZUORDNUNGSARBEIT (Lehrplan, live 02.12. geprüft, vom Paket bewusst nicht angelegt):
  - Eintrag 871 (RS I, Vektoren/Verschiebung): keine Zuordnung zu 46 Teil 2 (Thema 279); hängt live an 46 (Teil 1, ohne Etappenliste) und an 48.
  - Eintrag 909 (RS II/III): keine Zuordnung zu 46 Teil 2 (Thema 279); hängt nur an 48.
  - Eintrag 953 (RS II/III Kl. 8, Dreiecke): keine Zuordnung zu Thema 44.
  Pflicht je Kind hängt nicht daran (bewertung.pflicht_je_schulart); die Zuordnung wirkt auf Lehrplan-Matrix und „Pflicht-Flug“ im Schuljahr.
