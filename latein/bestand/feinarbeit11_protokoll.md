# Feinarbeit 11 – Protokoll Fassung 9 (13.12.2026)

Auftrag: Fassung 8 (bestand/alt_v8/) + Vorschläge der Feinarbeit 11 (bestand/feinarbeit11_vorschlaege/: verweise_ersatz.json, zusatzziele.json/.md) + Urteile des Zweitprüfers ChatGPT (ergebnisse/gpt/1795 und 1796 Buchverweise, 1798 Zusatzziele) = Fassung 9. Skripte (alle `python3 -I`) in /home/claude/skripte/feinarbeit11/f9/: `bau_f9.py` (Verweisersatz), `pruefen_f9.py` (Prüfungen, Rohergebnis `pruefung.json`, `bau_log.json`), `druckliste_f9.py`, `zusatzziele_f9.py`, `schulaufgabe_v2.py`, `saetze_v2.py`, `protokoll_f9.py`, `mass.py` (Abstandsmaß wie F8). Nicht committet.

## 0. Sicherung und Dateien

- Fassung 8 unverändert gesichert in `bestand/alt_v8/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit 129112054a2e4d33, 5c67e0ef3f66f34f, dfc9829a0f0536d1).
- Fassung 9: `bestand/lernziele.json` (SHA-256 beginnt mit 45b4096aca9c7dc7; gleiches JSON-Format, indent 1, ohne ASCII-Escapes). `lemmata.json` und `woerter.json` unverändert (Byte-Vergleich bestanden).
- Neu: `bestand/druckpruefliste_f9.md` und `.json` (24 Stellen), `bestand/zusatzziele.json` und `.md`, `bestand/feinarbeit11_protokoll.md` (diese Datei); Abschnitt „Feinarbeit 11“ in `korrekturen_offen.md`; Abschnitt „Fassung 9“ oben in `BERICHT.md`.
- Außerhalb von bestand/: `plan/aufbau_vorbereitung/muster_schulaufgabe_v2/` (Teil 2) und `plan/aufbau_vorbereitung/versuch_varianten/saetze_v2.json` + `aenderungen_v2.md` (Teil 3), je mit eigenem Protokoll bzw. Änderungsliste.

## A. Buchverweise (Teil 1a)

Quelle: `verweise_ersatz.json` (102 Einträge). Angewendet wurden die 62 Einträge mit geändertem Satz; nicht angewendet: 38 „Formen-Verweis bleibt“ und 2 Falschtreffer („Als Bild:“ in G-B1-L23-G1F, Regeltext und Teilkarte #1). Reihenfolge und Kennungen der 62 Zeilen in 1795 (Band 1: 33 Zeilen) und 1796 (Band 2 und 3: 29 Zeilen) stimmen mit den 62 Einträgen überein (Skriptprüfung Eintrag für Eintrag, Kennung und Ort). ChatGPT-Urteil: 42 „ok“ (Satz = Vorschlag, Zeichen für Zeichen geprüft), 20 „ändern“ (gilt ChatGPTs Ersatzsatz). Je Eintrag wurde `satz_alt` genau einmal im Regeltext (bzw. in der Teilkarte) gefunden und ersetzt.

Ergebnis: **62 Einträge ersetzt in 52 Schritten** (alle im Regeltext, dazu eine Teilkarte: G-B3-L51-G1F #3). Felder: `regel_stand` = „F9 eigen, ChatGPT geprüft“ (52 Schritte), `regel_abstand`/`regel_abstand_wert` neu berechnet (gegen `regel_alt`, wie in F8), `verweist_auf` bei 12 Schritten (nur Kennungen, die im Bestand genau existieren; 13 Einträge, G-B1-L15-G1F usw.; die vier T3.4/T3.5-Kennungen bleiben ohne `verweist_auf`, ChatGPT 1796 bestätigt: keinen ungesicherten Ersatzlink setzen), `teilkarten_stand` bei G-B3-L51-G1F = „F9, ChatGPT geprüft“. In keinem Teilkartentext kam ein ersetzter Satz vor (außer L51 #3 laut Vorschlag).

Eintragsarten (Vorschlag): uebung_gestrichen 19, tabelle_zu_formen 18, schrittverweis 12, seite_gestrichen 4, tabellenkennung_gestrichen 4, randhinweis_ersetzt 2, kasten_ersetzt 1, buchverweis 1, seite_ersetzt 1.

### A1. Die 20 Fälle, in denen ChatGPT den Vorschlag ändert (ChatGPTs Satz ersetzt den Vorschlag)

| Schritt | Ort | ChatGPT-Satz (gekürzt) |
|---|---|---|
| G-B1-L03-G2S | regel | Die Endung hilft dir, den Kasus zu bestimmen. Passen mehrere Fälle, entscheidet der Zusammenhang. |
| G-B1-L06-G2F | regel | Für das Präsens von posse setzt du pot- vor die Formen von esse, etwa pot-es „du kannst“. Vor s wird pot- zu pos-. |
| G-B1-L10-G1F | regel | Der Genitiv der Personalpronomina der 1. und 2. Person ist selten und fehlt deshalb hier unter „Formen“. |
| G-B1-L11-G1F | regel | Bei verschiedenen Deklinationen können die Endungen trotz KNG-Kongruenz verschieden sein (gladiātōr-ēs bon-ī). |
| G-B1-L11-G+F | regel | Ein Adjektiv kann als Substantiv gebraucht werden. Das nennt man Substantivierung. So kann bonum „das Gute“ bedeuten. |
| G-B1-L12-G+S | regel | Adjektive und Pronomina können im Neutrum Plural für Dinge stehen. Videō ea. bedeutet dann „Ich sehe diese Dinge.“ |
| G-B1-L14-G1F | regel | nōlle und mālle beugst du ähnlich wie velle (siehe Formen). |
| G-B1-L14-G2S | regel | Mit nōlī oder nōlīte und einem Infinitiv drückst du ein Verbot aus. |
| G-B1-L16-G1S | regel | Ein einzelnes, abgeschlossenes Ereignis vor diesem Hintergrund steht meist im Perfekt. Im Deutschen passt in Erzählungen meist ebenfalls das Präteritu… |
| G-B1-L18-G1S | regel | Geschafft! Du kennst jetzt den Infinitiv Präsens und den Infinitiv Perfekt im Aktiv. |
| G-B1-L20-G2S | regel | Ohne Rückbezug auf das Subjekt verwendest du hier die passende Form von is, ea, id. |
| G-B1-L21-G2F | regel | Ohne Längenzeichen sind eo, is und ii mehrdeutig. Sie können zu īre oder zu is, ea, id gehören. Zum Beispiel heißt īs „du gehst“, is dagegen „der“ ode… |
| G-B1-L24-G2F | regel | Das Futur II wird bei allen Perfektarten gleich gebildet (siehe Formen) und gilt auch für esse, posse und īre: esse: fuerō, fueris, fuerit, fuerimus, … |
| G-B3-L52-G2S | regel | Unter „Formen“ siehst du, wie der Ablativ Mittel, Grund, Trennung, Ort, Ausgangspunkt, Zeit oder Vergleich ausdrückt und wann eine Präposition steht. |
| G-B3-L54-G1S | regel | Unter „Formen“ findest du die bisher behandelten Infinitive und ihre Zeitverhältnisse im AcI. |
| G-B3-L54-G3S | regel | Besonders in indirekten Fragen drückt das PFA mit esse im Konjunktiv Nachzeitigkeit aus. |
| G-B3-L57-G1S | regel | Den Prohibitiv übersetzt du wie ein Verbot mit nōlī oder nōlīte und Infinitiv (Nōlī dubitāre! „Zögere nicht!“, Nōlīte dubitāre! „Zögert nicht!“). |
| G-B3-L57-G2F | regel | SUBSTANTIVISCH setzt du ali- vor die Formen von quis, quid. Hier lernst du den Singular aliquis „irgendjemand“ und aliquid „irgendetwas“. |
| G-B3-L60-G2S | regel | Quīdam vir sē Chrīstiānum esse cōnfitētur. – Ein gewisser Mann bekennt, dass er Christ ist. |
| G-B3-L62-WHS | regel | Unter „Formen“ findest du übersetzte Beispiele für das Gerundium im Genitiv, im Akkusativ mit ad und im Ablativ. |

Sachhinweise aus den Kopfzeilen von 1795/1796: „seid!“ nur am Satz mit es-te! einsetzen (G-B1-L05-G2F, so umgesetzt); L11-G1F braucht „können“; Beispiele zu L11-G+F und L12-G+S von ChatGPT ergänzt; L54-G1S hat beim Futur Passiv einen Strich, L62-WHS keinen Dativ (die ChatGPT-Sätze nennen nur die vorhandenen Fälle); L60-G2S übernimmt das Beispiel wortgleich aus G2F (Satz mit Übersetzung von ChatGPT „… bekennt, dass er Christ ist“; im Buchbeispiel steht „gesteht, ein Christ zu sein“, Übersetzung des Bestands nicht geändert); „nisī“ in L57-G2F bleibt Abschrift, Schulform nisi am Druck prüfen. T-Nummern und Drucklängen hat ChatGPT nach eigener Angabe nicht am Original verifiziert.

### A2. Lateinische Formen mit Längenzeichen

- Abgleich je Schritt: Wortstücke mit Längen-/Kürzezeichen aus altem Regeltext (F8) und `regel_alt`, die im neuen Regeltext fehlen: **0** (Prüfung bestanden). Die Formen der ersetzten Sätze stehen Zeichen für Zeichen wie im Vorschlag bzw. bei ChatGPT.
- Neue lateinische Formen mit Längenzeichen im Regeltext, die in keinem Quellfeld des Schritts (alter Text, Formen, Buchbeispiele, Text) stehen: **īs (G-B1-L21-G2F)**. Es ist **īs** in G-B1-L21-G2F („Zum Beispiel heißt īs „du gehst“, is dagegen …“, ChatGPT 1795). īs (2. Sg. Präsens von īre) ist regulär gebildet, steht aber nicht in den Formen des Schritts (dort nur das Perfekt); ich habe die Form wie von ChatGPT geliefert eingesetzt und den Schritt mit `am_druck_pruefen` markiert (Druckprüfliste Nr. 4).
- **Nicht geändert, aber ChatGPT will eine lateinische Form ändern:** „nisī“ (G-B3-L57-G2F, ChatGPT 1796: übliche Schulform nisi, am Druck prüfen). Der Regeltext behält „nisī“ (zwei Stellen), `regel_offen` = `am_druck_pruefen`, neue Stelle Nr. 24 der Druckprüfliste (S.151). Weitere Änderungswünsche an lateinischen Formen gibt es in 1795/1796 nicht.
- Schritte mit neu gesetztem `am_druck_pruefen`: G-B1-L21-G2F (Formulierung „im Buch gedruckt“ ersetzt, Form īs) und G-B3-L57-G2F (nisī).

## B. Zusatzziele (Teil 1b)

Geschrieben: `bestand/zusatzziele.json` und `.md`. **Nichts in lernziele.json eingefügt** (Summen bleiben 768 / 205 / 496 / 67, Prüfung unten). Aufgenommen: Fremdwörter (FW), Wortarten (WA), Wortbildung (WB), Wendungen aus dem Wortschatz (RW a), römische Zahlzeichen (IN-1), je mit Kennung, Beschreibung („Das Kind kann“), Stufe, Andockstellen, drei Aufgabenformaten (mit den Korrekturen aus 1798) und Start. Abschnitte: Aufbau-Gespräch (Sachwissen/Kultur, Textverständnis), später (Aussprache, Inschriften/Abkürzungen, Sentenzen), nicht aufgenommen (dum + Konjunktiv, Relativsatz ohne Bezugswort, Sinnrichtungen), jeweils mit ChatGPTs Urteil in einem Satz.

**Wo ChatGPT von der Vorschlagsdatei oder einer Entscheidung abweicht bzw. die Entscheidung fehlt (nicht selbst entschieden, oben in zusatzziele.md vermerkt):**

1. **Sinnrichtungen (SR, Nr. 3):** ChatGPT: „SR Nr. 3 fehlt in deiner Entscheidung“; der Vorschlag empfahl „aufnehmen (nur enger Zuschnitt)“. Vorläufig unter „nicht aufgenommen“ geführt, Entscheidung beim Projektleiter; ChatGPT rät zu einem Querverweis ab L15 ohne neue Parallelreihe.
2. **Startlektion Wendungen (RW a):** ChatGPT beginnt ab dem jeweiligen Wortschatzeintrag, spätestens L8 (honōre afficere), mit L15 als Bündelung; der Vorschlag nannte L15 als Beginn.
3. **Sammelschlüssel:** In der Vorschlagsdatei waren Wendungen/Sentenzen (RW) und Zahlzeichen/Inschriften/Abkürzungen (IN) je ein Sammelziel; ChatGPT verlangt eigene Schlüssel: umgesetzt (RW-1 und IN-1 aufgenommen, RW-2, IN-2, IN-3 später).
4. **Format- und Stufenänderungen** von ChatGPT (FW-3 Lücke → selbst nennen, WA-2 4 bis 6 Wörter zuerst, WB-2/3, RW-3 ohne deutsche Sprichwortlücke, IN-2/3 ersetzt, Stufen bei WA und IN erweitert) sind Redaktion am Vorschlag, kein Widerspruch zu einer Entscheidung. Die Entscheidung des Projektleiters liegt mir nicht als Datei vor; ich bin dem Auftrag gefolgt (fünf Ziele aufgenommen).
5. ChatGPT priorisiert Kultur und Textarbeit im Aufbau-Gespräch hoch (schon im ersten Pilot, mit bekanntem Text, Beleg und Transfer); das stimmt mit der Zuordnung zum Aufbau-Gespräch überein.

## C. Prüfungen (Skript pruefen_f9.py)

| Prüfung | Ergebnis |
|---|---|
| Summen (768 Einträge: 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele) | bestanden: {'eintraege': 768, 'schritt': 205, 'kann': 496, 'wortschatz': 67} |
| Kennungen und Reihenfolge identisch zu Fassung 8 | bestanden |
| lemmata.json und woerter.json byte-gleich zu Fassung 8 | bestanden |
| Feld-Diff 8 → 9: nur erlaubte Felder (regel, regel_stand, regel_abstand, regel_abstand_wert, regel_offen, regel_offen_hinweis, teilkarten, teilkarten_stand, verweist_auf), nur Grammatikschritte | bestanden (Verstöße: 0); geänderte Einträge: 52 (= die 52 gebauten Schritte: ja) |
| Längenzeichen: Wortstücke aus altem Regeltext und regel_alt im neuen Text vorhanden | bestanden, Abweichungen: 0 |
| Neue lateinische Form mit Längenzeichen ohne Quelle im Schritt | 1 Fund: īs (G-B1-L21-G2F), gemeldet, am_druck_pruefen |
| Kein ě (Hatschek) im neuen Regeltext | bestanden |
| Abstand (nah ab 55) | bestanden: Verteilung {'eigenstaendig': 122, 'mittel': 83}; kein Schritt ab 55; Höchstwert der 52 geänderten Schritte: 51; Abweichung gespeicherter Wert gegen Neuberechnung: 0 |
| Restverweise (Muster S.<Zahl>, Seite <Zahl>, Ü<Zahl>, Üb, T<Zahl>, Kasten, Tabelle, L<Zahl> G, siehe G<Zahl>, Grafik/Bild, Rubrik, Randhinweis/-merksatz, im Buch, Verweis) in allen 205 Regeltexten und allen Teilkarten | **0** außer Formen-Verweisen (51 Treffer „unter/siehe Formen“, „In den Formen“, „Die Formen zeigen/ordnen/stellen“; Formen-Feld jeweils gefüllt, nicht angewendet) und dem markierten Falschtreffer „Als Bild:“ (G-B1-L23-G1F) |
| Teilkarten: jede lateinische Form (Wortstück mit Längenzeichen) des Gesamttexts kommt in den Karten vor | bestanden (fehlend: 0) |
| Teilkarten-Wortzahl | 86 Karten in 26 Schritten; Karten über 90 Wörter unverändert: G-B1-L19-G1F #2 (92), G-B2-L34-G2S #1 (100), G-B3-L68-G2S #2 (97); geänderte Karte G-B3-L51-G1F #3: Wortzahl vorher und nachher 76 (Satz gleich lang, nur die Fassung des Randmerksatzes aus dem Vorschlag bestätigt) |
| verweist_auf: alle Kennungen existieren im Bestand | bestanden (unbekannt: 0) |

### Abstand der 52 geänderten Schritte (F8 → F9)

| Schritt | F8 | F9 | Klasse F9 |
|---|---|---|---|
| G-B1-L01-G3Fa | 38 | 35 | eigenstaendig |
| G-B1-L03-G2S | 41 | 39 | eigenstaendig |
| G-B1-L05-G1F | 30 | 26 | eigenstaendig |
| G-B1-L05-G2F | 43 | 42 | mittel |
| G-B1-L06-G1S | 44 | 40 | mittel |
| G-B1-L06-G2F | 43 | 35 | eigenstaendig |
| G-B1-L08-G2S | 26 | 21 | eigenstaendig |
| G-B1-L09-G1S | 45 | 43 | mittel |
| G-B1-L10-G1F | 47 | 44 | mittel |
| G-B1-L10-G2S | 36 | 35 | eigenstaendig |
| G-B1-L11-G+F | 51 | 33 | eigenstaendig |
| G-B1-L11-G1F | 45 | 42 | mittel |
| G-B1-L11-G1S | 47 | 44 | mittel |
| G-B1-L12-G+S | 33 | 29 | eigenstaendig |
| G-B1-L12-G1F | 34 | 29 | eigenstaendig |
| G-B1-L12-G2F | 30 | 30 | eigenstaendig |
| G-B1-L14-G1F | 51 | 51 | mittel |
| G-B1-L14-G2S | 43 | 44 | mittel |
| G-B1-L15-G1F | 48 | 46 | mittel |
| G-B1-L16-G1F | 31 | 30 | eigenstaendig |
| G-B1-L16-G1S | 48 | 34 | eigenstaendig |
| G-B1-L18-G1F | 48 | 36 | eigenstaendig |
| G-B1-L18-G1S | 20 | 20 | eigenstaendig |
| G-B1-L19-G2F | 37 | 35 | eigenstaendig |
| G-B1-L20-G2S | 37 | 34 | eigenstaendig |
| G-B1-L20-G3S | 37 | 33 | eigenstaendig |
| G-B1-L21-G2F | 48 | 36 | eigenstaendig |
| G-B1-L22-G1S | 32 | 32 | eigenstaendig |
| G-B1-L24-G2F | 35 | 24 | eigenstaendig |
| G-B2-L27-G1F | 40 | 40 | mittel |
| G-B2-L28-G1F | 41 | 42 | mittel |
| G-B2-L30-G2F | 31 | 31 | eigenstaendig |
| G-B2-L33-G1F | 39 | 39 | eigenstaendig |
| G-B2-L40-G1F | 26 | 27 | eigenstaendig |
| G-B2-L41-G1F | 40 | 40 | mittel |
| G-B2-L43-WHS | 42 | 41 | mittel |
| G-B2-L44-GESCHAFFT | 39 | 40 | mittel |
| G-B2-L45-GESCHAFFT | 38 | 39 | eigenstaendig |
| G-B3-L51-G1F | 28 | 28 | eigenstaendig |
| G-B3-L52-G1F | 44 | 42 | mittel |
| G-B3-L52-G2S | 42 | 33 | eigenstaendig |
| G-B3-L54-G1S | 48 | 49 | mittel |
| G-B3-L54-G3S | 47 | 34 | eigenstaendig |
| G-B3-L55-G2S | 41 | 39 | eigenstaendig |
| G-B3-L57-G1S | 50 | 42 | mittel |
| G-B3-L57-G2F | 41 | 39 | eigenstaendig |
| G-B3-L59-G1F | 50 | 49 | mittel |
| G-B3-L60-G2F | 50 | 50 | mittel |
| G-B3-L60-G2S | 37 | 29 | eigenstaendig |
| G-B3-L61-G1S | 44 | 42 | mittel |
| G-B3-L62-WHS | 40 | 35 | eigenstaendig |
| G-B3-L66-G1F | 31 | 31 | eigenstaendig |

Hinweis zum Abstand: gemessen wie in F8 gegen `regel_alt` (bei Schritten mit älterem `regel_alt`, z. B. Band 2 und G-B1-L13, gegen diesen). Größte Änderung des Abstandswerts durch die F9-Ersetzungen: 18 Punkte.

## D. Offenes

- Druckprüfliste: 24 Stellen (Band 1: 5, Band 2: 17, Band 3: 2); neu gegenüber F8: G-B3-L57-G2F (nisī); aktualisiert: G-B1-L21-G2F.
- G-B1-L12-G+S: ChatGPTs zwei Sätze zu „Videō ea.“ stehen jetzt vor dem erhaltenen Satz „– „Ich sehe dies.““ (Übersetzungsalternative aus dem alten Text); ob die Dopplung „Ich sehe diese Dinge.“ – „Ich sehe dies.“ gewollt ist, ist nicht geklärt. Ebenso G-B1-L16-G1S: Der ChatGPT-Satz „Im Deutschen passt in Erzählungen meist ebenfalls das Präteritum.“ steht neben dem früheren Satz zum Imperfekt („Im Erzähltext passt im Deutschen meist das Präteritum“); keine Dopplung entfernt, da nicht verlangt.
- G-B3-L60-G2S: ChatGPTs Übersetzung „Ein gewisser Mann bekennt, dass er Christ ist.“ weicht von der Buchübersetzung im Feld buchbeispiele („gesteht, ein Christ zu sein“) ab; buchbeispiele nicht geändert.
- Zusatzziele: siehe zusatzziele.md, Abschnitt „Hinweise für den Projektleiter“.
