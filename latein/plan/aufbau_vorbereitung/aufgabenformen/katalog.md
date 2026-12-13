# Katalog der Aufgabenformen für die Latein-App

Stand 13.12.2026. Entscheidung des Auftraggebers (13.12.2026): *KI nur da, wo wir sie unbedingt brauchen; den Rest soll das System selbst können.* Der Katalog ordnet deshalb jede Form danach ein, wer die Antwort prüft.

**Einstufung:** **S** = das System prüft allein und sicher (nur Vergleich mit einer eindeutigen Lösung). **S+** = das System prüft allein, aber mit einer kleinen hinterlegten Lösungsmenge und einem Knopf „war doch richtig“, mit dem das Kind eine Antwort melden kann, die der Autor dann in die Menge aufnimmt oder ablehnt. **K** = ein Sprachmodell ist nötig. **N** (nur in `zuordnung.md`) = nicht in der App prüfbar (Recherche, Gruppenarbeit, mündlich).

**Kennzeichnung:** *Gemessen* = Zahl aus den Versuchen (modelltest_ergebnis.md, versuch_ergebnis.md, bausteine.md) oder aus den Daten. *Urteil* = meine Bewertung. *Annahme* = nicht belegt.

## 0. Was die Schule prüft und was daraus für die Formen folgt

- Schulaufgabe Klasse 6–8 (Bayern, nach Schulseiten, nicht amtlich bestätigt): Teil A freie Übersetzung eines lateinischen Textes (60–70 Wörter) zu **3/4** der Note, Teil B Aufgabenteil zu **1/4** (Sprache höchstens 1/3, Textarbeit, kultureller Kontext).
- Der amtliche Jahrgangsstufentest Latein 6 (ISB, 2025, 45 BE, 20 Aufgaben) hat **keine Übersetzung**: Ankreuzen, Unterstreichen, Zuordnen, Reihenfolge, Einzelwörter. Meine Zählung nach der Aufgabenliste in `bayern_amtlich.md` (Typzuordnung dort durch das Abrufwerkzeug, nicht am Layout geprüft; Urteil): **37 von 45 BE (82 %) sind mit S-Formen prüfbar, 8 BE (18 %) mit S+ (Aufgaben 4, 14, 18: deutsches Wort für ein lateinisches), 0 BE brauchen K.** Teil B der Schulaufgabe lässt sich also ohne Sprachmodell üben und prüfen. Teil A (3/4) nicht.
- Fehlerarten, die ein Fehlerkatalog für Anfänger nennt (`gpt_ideenrunde_1740-1745.md`, 36 Hypothesen): Endung überlesen, Subjekt/Objekt vertauscht, Kasus der Präposition, Tempus/Zeitverhältnis, Konstruktion nicht erkannt, falsche Vokabel. Die meisten lassen sich mit S-Formen gezielt provozieren und erkennen (Störantworten mit Fehlerart-Etikett).

## 1. Übersicht

| ID | Form | Klasse | Kind tut | Misst |
|---|---|---|---|---|
| A01 | Auswahl, eine richtige | S | eine von 3–5 Antworten wählen | Wiedererkennen von Form, Regel, Bedeutung, Textinhalt |
| A02 | Auswahl, mehrere richtige | S | mehrere Antworten markieren | wie A01, vollständiger |
| A03 | Zuordnen | S | Paare/Gruppen bilden | Wortschatz, Formen ↔ Regel, Kultur |
| A04 | Reihenfolge | S | Elemente ordnen | Handlungsablauf, Zeitfolge, Stufen eines Verfahrens |
| A05 | Lückentext mit Auswahl | S | Lücke aus Kasten/Liste füllen | Formwahl im Satz |
| A06 | Form bestimmen (antippen) | S | Kasus/Numerus/Genus bzw. Person/Tempus/Modus antippen | Erkennen von Formen |
| A07 | Form tippen | S | lateinische Form oder Zahl eintippen | Bilden von Formen |
| A08 | Wörter/Satzglieder markieren | S | Wörter im lateinischen Satz antippen | Satzbau, Konstruktion, Belegstellen |
| A09 | Übersetzung aus deutschen Bausteinen | S+ | deutschen Satz aus Bausteinen setzen | Übersetzungsentscheidungen, Zeit, Rolle, Vokabel |
| A10 | Wort-für-Wort-Gitter | S | je lateinischem Wort Bedeutung und Form wählen | Wortschatz und Bestimmung im Satz |
| A11 | Kurze freie Eingabe, geschlossene Lösungsmenge | S+ | deutsches Wort/Wendung eintippen | Wortschatz, Wiedergabe einer Form |
| A12 | Freie Übersetzung eines Satzes | K | deutschen Satz selbst schreiben | Übersetzen als Ganzes |
| A13 | Freie Übersetzung eines Textes | K | Text satzweise selbst übersetzen | Schulaufgabe Teil A |
| A14 | Freie Erklärung/Begründung | K | in eigenen Worten erklären | Verständnis, Begründen |
| A15 | Fragen zum Text, geschlossen | S | ankreuzen, Textstelle antippen, ordnen | Textverständnis ohne Übersetzung |
| A16 | Fragen zum Text, frei | K | Frage in eigenen Worten beantworten | wie A15, offener |
| A17 | Übersetzung korrigieren | S | Fehler in vorgegebener Übersetzung antippen, Ersatz wählen | Fehlerkenntnis |
| A18 | Lateinischen Satz aus Wortbausteinen bauen | S+ | lateinische Wörter/Formen ordnen | lateinischen Satzbau |
| A19 | Karteikarte mit Selbsteinschätzung | S | Karte ansehen, aufdecken, „gewusst/nicht“ | Wortschatz-Abruf (ohne Messung) |

Ergänzt gegenüber dem Auftrag: A15/A16 (Fragen zum Text in geschlossen/frei geteilt), A17 (Übersetzung korrigieren, Titel einer amtlichen illustrierenden Aufgabe GYM_L2_7.4(3) ist in `bayern_vorgaben.md` genannt; ihren Inhalt habe ich nicht gesehen), A18, A19.

## 2. Gemeinsame Regeln aller Eingabeformen (Urteil)

- **Normalisieren vor jedem Vergleich:** Kleinschreibung, ß = ss, ae/oe/ue = ä/ö/ü, Satzzeichen und doppelte Leerzeichen weg (wie `vergleich.py` im Versuch).
- **Längenzeichen:** Die App zeigt sie an. Das Kind tippt sie **nicht**. Das System vergleicht nach Entfernen der Längenzeichen (ā → a). Wo zwei Formen sich *nur* durch die Länge unterscheiden (venit/vēnit, hīc/hic), kennzeichnet der Autor die Aufgabe („mehrdeutig ohne Länge“) und fragt nur eine Lesart ab oder akzeptiert beide. Die Verwechslungsanalyse nennt 322 formgleiche Formgruppen, davon 217 auch mit Längenzeichen identisch (also 105, die nur die Länge trennt; gezählt, `analyse_verwechslung.md`).
- **Tippfehler:** In Latein-Eingaben kein Abstand erlaubt, aber ein Hinweis „meintest du …?“ mit zweitem Versuch, wenn die Eingabe keine Form des Wörterbuchs ist und Abstand 1 zu einer Sollform hat. In deutschen Kurzeingaben (A11) Abstand 1 ab 5 Buchstaben erlaubt (Annahme; im Versuch wurde die Hälfte der richtigen Antworten mit Tippfehlern von der Variantenliste abgelehnt, gemessen: r3 16 von 30).
- **Raten-Schutz bei Auswahlformen:** mindestens 4 Optionen, Optionen mischen, Störantworten aus dem Fehlerkatalog, „sitzt“ erst nach richtigen Antworten an verschiedenen Tagen (Annahme).
- **„War doch richtig“:** Das Kind meldet eine abgelehnte Antwort. Die App merkt sie sich mit Aufgabe und Antwort für Autor/Eltern. Ob das Kind sofort Punkte bekommt, ist eine offene Entscheidung (Missbrauch: jede Ablehnung melden). Vorschlag: höchstens 3 Meldungen je Tag, Punkte erst nach Freigabe (Annahme).

## 3. Die Formen im Einzelnen

### A01 Auswahl, eine richtige — **S**
- **Kind tut:** Aus 3–5 Antworten die richtige wählen (z. B. „Welche Zeit ist amāvit?“).
- **Misst:** Wiedererkennen. Gut für Regeln, Formen, Wortbedeutung im Satz, Textinhalt.
- **Prüfregel:** Gewählte Option-ID = Soll-ID. Sonst Rückmeldung mit dem Hinweis der gewählten Störantwort.
- **Daten je Aufgabe:** Frage, 1 richtige Option, 2–4 Störoptionen je mit Fehlerart und Hinweis (aus dem Fehlerkatalog), optional Bild.
- **Schwäche und Gegenmittel:** Raten (1/n) und Ausschließen. Mittel: ≥ 4 Optionen, plausible Störantworten, Wiederholung nach Abstand mit neu gewürfelten Störoptionen, nicht nur ein Treffer zählt.
- **Einstufung:** S. Es gibt genau eine Lösung; der Vergleich ist eindeutig.

### A02 Auswahl, mehrere richtige — **S**
- **Kind tut:** Alle zutreffenden Antworten markieren.
- **Prüfregel:** Alles-oder-nichts: Menge = Sollmenge. Teilpunkte (Vorschlag nach Regel des ISB-Tests 2025: +1 je richtigem Kreuz, −1 je überzähligem, nicht unter 0; gesehen in `bayern_amtlich.md`).
- **Daten:** Optionsliste, Sollmenge, ggf. Anzahl-Hinweis „n richtige“.
- **Schwäche:** Mit Anzahl-Hinweis leichter zu raten. Mittel: ohne Hinweis, Mindestzahl Optionen 5.
- **Einstufung:** S (Mengenvergleich).

### A03 Zuordnen — **S**
- **Kind tut:** Elemente ziehen oder verbinden (Wort ↔ Bedeutung, Form ↔ Regel, Gebäude ↔ Funktion).
- **Prüfregel:** Jedes Element muss auf seine Sollgruppe; Ergebnis = Anteil richtiger Paare; „gelöst“ = alle.
- **Daten:** Elemente, Ziele, Lösungstabelle, überzählige Ziele (ein bis zwei).
- **Schwäche:** Das letzte Paar ergibt sich durch Ausschluss. Mittel: Überzahl, mehrere Elemente je Ziel.
- **Einstufung:** S.

### A04 Reihenfolge — **S**
- **Kind tut:** Elemente in die richtige Folge bringen (Handlung eines Lesestücks, Zeitstrahl).
- **Prüfregel:** Folge = Sollfolge, bei gleichwertigen Elementen = eine der erlaubten Folgen; Teilpunkt über paarweise richtige Ordnung.
- **Daten:** Elemente, Sollfolge(n).
- **Schwäche:** Bei weniger als 5 Elementen Raten möglich; Aufgabe selten in den Buch-Übungen (4 Teile gezählt).
- **Einstufung:** S.

### A05 Lückentext mit Auswahl — **S**
- **Kind tut:** In einen lateinischen oder deutschen Satz Formen/Wörter aus einem Kasten einsetzen.
- **Prüfregel:** Je Lücke Option = Soll (oder in der zulässigen Menge, z. B. beide Wiedergaben „gern/gerne“).
- **Daten:** Satz mit Lücken, Kasten (mit Überzahl), Soll je Lücke, zulässige Alternativen.
- **Schwäche:** Der Kasten liefert die Form; gemessen wird Erkennen, nicht Bilden. Mittel: Überzahl im Kasten; später A07.
- **Einstufung:** S.

### A06 Form bestimmen (antippen) — **S**
- **Kind tut:** Zu einer lateinischen Form (isoliert oder im Satz) Kasus, Numerus, Genus bzw. Person, Numerus, Tempus, Modus, Diathese antippen.
- **Prüfregel:** Gewählte Merkmale = eine der erlaubten Bestimmungen. Bei mehrdeutiger Form im Satz: die Lesart, die im Satz passt (Daten); isoliert: **alle** Lesarten verlangt oder nur eine gefragt. Teilpunkte je richtigem Merkmal.
- **Daten:** Form, Liste aller möglichen Bestimmungen (aus den Formentabellen der Grammatikschritte und der Formgleichheitsliste), die im Satz zutreffende, Satzkontext.
- **Schwäche:** Eine Bestimmung ist kein Verstehen; mehrdeutige Endungen (-ae, -is) brauchen den Satz. Mittel: Kontextsatz; Zusammenspiel mit A08.
- **Einstufung:** S. Die erlaubten Bestimmungen stehen eindeutig in den Formentabellen.

### A07 Form tippen — **S**
- **Kind tut:** Zu einer vollständig angegebenen Aufgabe („3. Pl. Perfekt Aktiv von laudāre“) die lateinische Form eintippen, oder eine Zahl, oder ein einzelnes lateinisches Wort aus dem Deutschen.
- **Prüfregel:** Eingabe normalisieren (Längenzeichen entfernen). Treffer, wenn gleich einer Sollform der Aufgabe (zulässige Varianten wie amāvērunt/amāvēre stehen in der Menge). Sonst Diagnose: Ist die Eingabe eine Form derselben Wortfamilie, nennt die App deren Bestimmung („das ist die 3. Sg. Perfekt“). Aufgabe muss **genau eine** Lösung ergeben (alle Angaben vollständig).
- **Daten:** Lemma, Angaben (Person, Numerus, Tempus, Modus, Diathese oder Kasus, Numerus, Genus), Sollform(en) mit Längenzeichen, zulässige Varianten, Flag „mehrdeutig ohne Länge“, Gegenformen für die Diagnose (aus der Formentabelle).
- **Schwäche:** Das Kind tippt keine Längenzeichen; die App prüft sie nicht. Mittel: Länge getrennt prüfen (A01 „welche Silbe ist lang?“, A06) oder nicht prüfen und offen sagen (Entscheidung). Ohne Hilfe sieht das Kind die Lösung nicht (gut für Bilden).
- **Einstufung:** S, wenn die Aufgabe eindeutig ist; die Menge der Varianten ist klein und vom Autor ausgeschrieben, nicht geraten.

### A08 Wörter/Satzglieder markieren — **S**
- **Kind tut:** Im lateinischen Satz oder Text Wörter antippen: „Markiere das Subjekt“, „Markiere das Bezugswort des Partizips“, „Belege mit einer Textstelle“.
- **Prüfregel:** Menge der angetippten Wortpositionen = Sollmenge der Frage; mehrere zulässige Mengen (nur Kernwort oder ganze Gruppe); Teilpunkt über Anteil.
- **Daten:** Satz mit durchnummerierten Wörtern, je Frage Sollmenge(n).
- **Schwäche:** Satzgliedgrenzen strittig. Mittel: Frage so stellen, dass der Kern genügt; zulässige Mengen vorab festlegen. Wird auch in Teil B der Schulaufgabe verlangt („unterstreiche“).
- **Einstufung:** S.

### A09 Übersetzung aus deutschen Bausteinen (mit Störbausteinen) — **S+**
- **Kind tut:** Zum lateinischen Satz aus einer Ablage deutscher Bausteine (Wörter/Wortgruppen) die Übersetzung zusammensetzen. Die Ablage enthält die richtigen Bausteine und Störbausteine: falscher Kasus/Artikel, falsche Zahl, falsche Zeit/Person, verwechselte Vokabel, fehlende Verneinung.
- **Misst:** Die Entscheidung je Satzteil (Rolle, Kasus, Zeit, Vokabel) in deutscher Wiedergabe. Nicht: eigenes Formulieren, Ausdruck, flüssiges Deutsch.
- **Prüfregel:** Jeder Baustein gehört zu einer **Rolle** (dem lateinischen Wort, das er wiedergibt). Angenommen, wenn (1) alle gewählten Bausteine „richtig“ sind, (2) alle nötigen Rollen genau einmal vorkommen (optionale darf fehlen), (3) die Rollenfolge in der Liste erlaubter Folgen steht. Sonst Rückmeldung nach Fehlerart des Störbausteins („Kasus“, „Zeit“) oder „fehlt: nicht“, „Reihenfolge“.
- **Daten je Satz:** richtige Bausteine je Rolle (Buchbedeutungen, 1–3 Synonyme), Störbausteine mit Fehlerart und Herkunft, erlaubte Reihenfolgen (kompakt als Muster), Aufwand siehe `bausteine.md`.
- **Gemessen (12 Sätze, 96 Antworten):** Kein falscher Satz wurde durchgewinkt (0 von 48). Fehler messbar: 15 von 48 mit regelhaft erzeugten Störbausteinen, 48 von 48 nach Nachbesserung. Richtige Antworten baubar: wortnahe und mit Tippfehlern (r1, r3) 24 von 24 nach Nachbesserung, freie und umständliche (r2, r4) 2 von 24. Details `bausteine.md`.
- **Schwäche und Gegenmittel:** (1) Raten/Ausschließen: offensichtlich falsche Störbausteine (die Herrinnen bei einer Herrin). Mittel: Störbausteine, die für sich gutes Deutsch sind. (2) Einschränkung der Ausdrucksfreiheit (siehe gemessen). Mittel: Zusatzbausteine für häufige Synonyme, Knopf „war doch richtig“; Aktiv/Passiv-Umbau bleibt nicht baubar. (3) Aufwand je Satz 14–23 min von Hand (Annahme). (4) Vorgegebene Bausteine zeigen schon, wie der Satz gegliedert ist; das Kind erkennt, es erzeugt nicht.
- **Einstufung:** S+. Die Prüfung selbst ist exakt (keine Fehlentscheidung im Versuch), aber richtig/falsch hängt von Bausteinen und Mustern ab, die ein Mensch pflegen muss; unvorhergesehene richtige Formulierungen werden abgelehnt (daher der Knopf).

### A10 Wort-für-Wort-Gitter — **S**
- **Kind tut:** Der lateinische Satz steht in einer Zeile; unter jedem Wort wählt das Kind die deutsche Bedeutung und die Bestimmung (Kasus/Numerus bzw. Person/Zeit) aus je 3–4 Möglichkeiten.
- **Prüfregel:** Je Zelle Option = Soll; Ergebnis = Anteil richtiger Zellen.
- **Daten:** je Wort Lemma, Form, Bestimmung, Buchbedeutungen, Störoptionen. Für die 30 Versuchssätze liegt das als `wortnachweis` in `saetze_v2.json` vor; für andere Sätze müsste es erstellt werden (Annahme: aus lemmata.json + Formentabellen teilautomatisch).
- **Misst:** Wortschatz und Bestimmung im Satz; nicht Satzbau, nicht Formulierung.
- **Schwäche:** Das Kind sieht den Satz nie als Ganzes übersetzt. Mittel: danach A09.
- **Einstufung:** S (je Zelle eine Lösung).

### A11 Kurze freie Eingabe mit geschlossener Lösungsmenge — **S+**
- **Kind tut:** Ein deutsches Wort oder eine kurze Wendung eintippen: Bedeutung einer Vokabel, deutsche Wiedergabe einer Form („sie lobten“), ein lateinisches Ausgangswort zu einem Fremdwort.
- **Prüfregel:** Normalisieren. Treffer, wenn gleich einer **Buchbedeutung** (`lemmata.json`, `bedeutungen_gesamt`, bei „;“ und „,“ getrennt) oder einer vom Autor ergänzten zulässigen Wiedergabe; Artikel egal; Abstand 1 ab 5 Buchstaben akzeptiert. Bedeutung des **Verwechslungspartners** (aus der Verwechslungsanalyse) → Hinweis „das ist …“. Sonst abgelehnt mit dem Knopf „war doch richtig“; die Meldung ergänzt bei Freigabe die Menge.
- **Daten:** Lemma, Buchbedeutungen, zusätzliche zulässige Wiedergaben, bei Formaufgaben die zulässigen Wiedergaben der Form (Perfekt „hat gelobt“/Präteritum „lobte“), Verwechslungspartner.
- **Schwäche:** Synonyme und Fügungen, die der Autor nicht kannte; Tippfehler. Mittel: Knopf, Abstand, Bedeutungsliste großzügig führen. Im Versuch (ganze Sätze) erkannte die Variantenliste nur 51 von 120 richtigen Antworten; für Einzelwörter ist die Menge viel kleiner, aber **nicht gemessen** (Annahme).
- **Einstufung:** S+ wegen hinterlegter Menge und Knopf. Kein Modell nötig.

### A12 Freie Übersetzung eines Satzes — **K**
- **Kind tut:** Den deutschen Satz selbst schreiben.
- **Prüfregel (Vorschlag, Urteil):** Zuerst prüft die App selbst: exakter Treffer in der Variantenliste/Musterlösung oder einer bereits freigegebenen früheren Antwort → angenommen (ohne Modell). Alles andere geht an das Sprachmodell mit Latein, Musterlösung(en), Bestimmung der Wörter und der Aufforderung, richtig/falsch plus Fehlerart zu liefern. Die App hält sich an die Entscheidung des Modells und speichert die Antwort als künftigen Treffer.
- **Gemessen:** Variantenliste allein: von 120 richtigen Antworten 51 erkannt, von 120 falschen 118 abgelehnt. Sprachmodelle (Temperatur 0, 30 Sätze): GPT-6 Luna mit Denken „low“ 112/120 richtige angenommen, 120/120 falsche abgelehnt, 1,7 s im Mittel (2,7 s bei 95 %), 0,022 $ für 240 Anfragen; Claude Haiku 5.5 „low“ 113/120 richtige angenommen, 118/120 falsche abgelehnt (2 falsch durchgewinkt); ohne Denken (Haiku) 12 falsch durchgewinkt, Typ f2 (Zeit/Zahl/Person). Gegenprobe der Soll-Urteile mit Claude Sonnet 5.5: 23 von 24 übereinstimmend. Nur richtig/falsch geprüft; ob Fehlerart und Hinweis stimmen, ist **nicht ausgewertet**.
- **Daten:** Satz, Musterlösung(en), Wortnachweis, Fehlerrubrik.
- **Schwäche:** Modellfehler (Durchwinken von Zeit-/Zahlfehlern); künstliche Testantworten. Mittel: Denken „low“, Temperatur 0, Wortnachweis mitgeben, spätere Stichprobe durch Eltern.
- **Einstufung:** K. Gemessen: Ohne Modell nimmt die App mehr als die Hälfte der richtigen Antworten nicht an; das wäre für das Kind eine entmutigende Fehlerquote.

### A13 Freie Übersetzung eines Textes — **K**
- **Kind tut:** Einen Text von rund 60–70 Wörtern (Schulaufgabe Teil A) frei übersetzen.
- **Prüfregel (Vorschlag):** Text in Sätze mit je eigener Musterlösung zerlegen (Daten), jeden Satz wie A12 prüfen, Ergebnis je Satz und als Fehlerzahl. Die Umrechnung in eine Note (Schulseiten: Fehlersprung 2,5–4,5 Fehler je Note) ist **nicht amtlich** belegt; die App sollte nur Fehler je Satz zeigen.
- **Daten:** Text, Satzgrenzen, Musterlösung je Satz mit Zuordnung.
- **Schwäche:** Das Kind kann Satzgrenzen ändern; Sätze zusammenziehen. Mittel: Kind übersetzt Satz für Satz in vorgegebenen Feldern (Textfluss geht verloren).
- **Einstufung:** K.

### A14 Freie Erklärung/Begründung — **K**
- **Kind tut:** Antwort in eigenen Worten („Erkläre, warum hier ein Ablativus absolutus steht“).
- **Prüfregel (Vorschlag):** Das Sprachmodell prüft gegen 2–3 hinterlegte Kernaussagen (ja/nein je Kernaussage). Ersatz ohne Modell: die Begründung aus 3–4 vorgegebenen Sätzen wählen (A01). Stichwortprüfung („Antwort enthält Ablativus absolutus“) ist S+, prüft aber nur das Fachwort, nicht das Verständnis (Wortsalat besteht).
- **Daten:** Frage, Kernaussagen, Musterantwort, Pflichtbegriffe.
- **Gemessen:** Nichts. Der Modelltest betraf nur Übersetzungen (Annahme: Erklärungen ähnlich verlässlich, ungeprüft).
- **Einstufung:** K, mit Ersatz A01/A15. Der ISB-Test 2025 hat keine freie Erklärung (0 BE).

### A15 Fragen zum Text, geschlossen — **S**
- **Kind tut:** Zu einem bekannten lateinischen Lesestück (ohne Übersetzung) ankreuzen, Textstellen antippen (Belegen), ordnen oder zuordnen. So fragt Teil B der Schulaufgabe (Ankreuzen zum Textinhalt, Belegen mit Textstellen, nach `bayern_vorgaben.md`).
- **Prüfregel:** wie A01/A02 (Ankreuzen), A08 (Belegstelle antippen), A04 (Reihenfolge); Mehrfachkreuz bei Einfachwahl = 0 (Regel des ISB-Tests, gesehen).
- **Daten:** Lesetext (lateinisch), Fragen, Optionen, Sollmengen der Belegstellen.
- **Schwäche:** Weltwissen und Raten; Text muss bekannt sein (Teil B beruht auf einem im Unterricht übersetzten Lesestück). Mittel: Störantworten mit Textbezug, Belegstellen verlangen.
- **Einstufung:** S.

### A16 Fragen zum Text, frei — **K**
- Wie A14 für Textfragen. Ersatz: A15. Der ISB-Test hat keine solche Aufgabe (0 BE).

### A17 Übersetzung korrigieren — **S**
- **Kind tut:** Sieht den lateinischen Satz und eine fehlerhafte deutsche Übersetzung. Tippt die fehlerhafte Stelle an und wählt aus 3–4 Ersatzformulierungen die richtige.
- **Prüfregel:** Angetippte Positionen = Fehlerpositionen; gewählter Ersatz = Soll. Fehlerart je Fehler gespeichert, wird dem Kind gezeigt.
- **Daten:** Satz, fehlerhafte Übersetzung, Fehlerliste (Position, Fehlerart, Ersatzoptionen). Die Fehler können aus den Störbausteinen von A09 gebildet werden (Wiederverwendung der Daten).
- **Misst:** Fehler erkennen und benennen, nicht selbst vermeiden. Dafür ohne Modell prüfbar und ohne Ausdrucksproblem.
- **Schwäche:** Der Autor setzt die Fehler, das Kind sieht sie nur; Zusatznutzen: Kinder lernen die typischen Fehlerarten kennen.
- **Einstufung:** S.

### A18 Lateinischen Satz aus Wortbausteinen bauen — **S+**
- **Kind tut:** Aus lateinischen Wörtern/Formen (Wortbausteinen) einen vollständigen Satz bilden (Relativsatz, AcI, Nebensatz).
- **Prüfregel:** Formen müssen den Sollformen entsprechen; Reihenfolge in einer hinterlegten Menge erlaubter Folgen (lateinische Wortstellung ist frei, deshalb S+).
- **Daten:** Bausteine, Sollformen, erlaubte Folgen oder Regeln (Subjekt, Prädikat, Nebensatzeinleiter).
- **Schwäche:** Zu viele richtige Folgen. Mittel: Aufgabe verlangt nur Teilordnung; Knopf.
- **Einstufung:** S+.

### A19 Karteikarte mit Selbsteinschätzung — **S, aber ohne Messung**
- **Kind tut:** Karte lesen (lateinisches Wort), Bedeutung überlegen, aufdecken, „wusste ich/wusste ich nicht“ wählen.
- **Prüfregel:** Keine. Das Kind bewertet sich selbst.
- **Schwäche:** Selbsteinschätzung ist unzuverlässig (Scheinsicherheit, Idee 07 in `gpt_ideenrunde`). Mittel: In der nächsten Runde dasselbe Wort mit A11 oder A01 prüfen; Abruf mit Abstand.
- **Einstufung:** S nur im Sinn „kein Modell nötig“; liefert keine Messung. Gut zum Neulernen, nicht zum Prüfen.

## 4. Wo eine S-Form das Ziel nur teilweise misst (Urteil)

| Ziel | S-Form | Was fehlt |
|---|---|---|
| Satz frei und flüssig übersetzen (Schulaufgabe Teil A, 3/4) | A09 Bausteine, A10 Gitter, A17 Korrektur | eigene Formulierung, Ausdruck, Satzbau im Deutschen; das ist K (A12, A13) |
| Formen bilden | A07 | Längenzeichen werden nicht geprüft; Form im Satz anzuwenden prüft erst A09/A12 |
| Form erkennen | A06 | Bestimmen ≠ Verstehen im Satz; mehrdeutige Endungen nur mit Kontext |
| Wörter lernen | A19 | keine Messung; erst A11/A01 prüft |
| Textverständnis | A15 | Wiedererkennen statt Produktion; Raten über Weltwissen |
| Begründen/Erklären | A01-Ersatz | Formulierung und Argumentation |
| Wortschatz in der Lektüre | A11 | Fügungen und Synonyme außerhalb der Menge |
| Kultureller Kontext | A01–A04 | Wissen, kein Können |

## 5. Zahlen zur Einordnung (gezählt)

- Die 886 Buch-Übungen verteilen sich auf die Formen (Details `zuordnung.md`): S 214, S+ 162, K 461, N 49 (Klasse = schwerste Klasse der Teile). Mit Ersatzformen für jeden K-Teil bleibt K bei 0, aber 461 Übungen werden nur teilweise abgedeckt.
- Von den 496 Kann-Zielen lassen sich 389 vollständig mit S/S+ messen, 102 nur mit K als Ergänzung (freie Formulierung), 5 nur mit K (Ziel verlangt freie Wiedergabe).
