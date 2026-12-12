# Protokoll Feinarbeit 9: eigene Regeltexte Band 1 und 3

## Zahlen
- lernziele.json: 205 Grammatikschritte (B1 78, B2 77, B3 50).
- Bearbeitet: 125 Schritte (B1 75, B3 50). B1 L13 (3 Schritte, bereits erledigt) und Band 2 nicht angefasst.
- Ausgabe: /home/claude/ergebnisse/feinarbeit9/regeltexte_neu.json (Liste mit id, regel_alt, regel_neu, hinweis nur bei 15 Schritten). Maßgebliche Dateien unverändert.
- Skripte: /home/claude/skripte/feinarbeit9/ (pruefen.py, zeige.py, apply.py, Textteile in teile/).

## Prüfergebnisse
- Vollständigkeit: alle 125 Schritte aus B1 und B3 (außer B1 L13) enthalten, keine fehlenden, keine überzähligen.
- Längenzeichen: jede lateinische Form/jedes Wortstück mit Längen- oder Kürzezeichen (ā ē ī ō ū, ĕ usw.) aus regel_alt kommt in regel_neu vor (0 Abweichungen; geprüft auf Wortstück-Ebene, Bindestriche trennen).
- Überschneidung 5-Wort-Folgen (ohne lateinische Wörter mit Längenzeichen, Groß/Klein ignoriert): höchstens 15,0 %, Mittel 6,3 %. Nach der ersten Fassung lagen 92 Schritte über 15 %; sie wurden in zwei weiteren Durchgängen umgeschrieben, jetzt keiner mehr über 15 %.
- Wörtlich übernommene Sätze (mehr als 6 Wörter): 3, nur Lateinbeispiele/Wörterbucheintrag (adulēscentium-Eintrag, Cōpiae tuae timent…, monēbō-Reihe).
- Restüberschneidungen bestehen fast nur aus Fachwörtern und Übersetzungen der Buchbeispiele (z. B. „ich habe gewollt“), die inhaltlich nicht änderbar sind.

## 10 Beispiele (Kurzform, Anfang)

**G-B1-L01-G1F**
- alt: Lateinische Verben setzen sich aus Bausteinen zusammen: Stamm (trägt die Wortbedeutung, z. B. sedē- = sitz-) und Endung (zeigt, um welche Form es sich handelt, z. B. -re …
- neu: Ein lateinisches Verb besteht aus mindestens zwei Bausteinen: dem Stamm, der die Bedeutung liefert (sedē- heißt „sitz-“), und einer Endung, die verrät, um welche Form es …

**G-B1-L03-G2F**
- alt: Der Akkusativ (4. Fall) antwortet auf die Frage 'Wen oder Was?'. Er wird gebildet, indem an den Basisteil die Endungen für den Akkusativ angefügt werden: domin-am 'die/ei …
- neu: Der 4. Fall heißt Akkusativ und fragt „Wen oder was?“. Du erhältst ihn, wenn du an den Basisteil die passende Akkusativendung setzt: domin-am „die/eine Herrin“, domin-um …

**G-B1-L09-G2S**
- alt: Die Präpositionen in und sub sind Sonderfälle, da sie mit zwei Kasus stehen können: Mit Akkusativ geben sie die Bewegungsrichtung an und antworten auf die Frage 'Wohin?'. …
- neu: Eine Sonderrolle spielen in und sub: Sie können mit zwei verschiedenen Kasus stehen. Mit dem Akkusativ bezeichnen sie die Richtung einer Bewegung (Frage „Wohin?“), mit de …

**G-B1-L17-G2S**
- alt: Der Dativ kann im Lateinischen in Verbindung mit einer Form von esse den Besitzer einer Sache angeben. Bei der Übersetzung ins Deutsche wird die Form von esse mit „haben, …
- neu: Zusammen mit einer Form von esse kann der Dativ im Lateinischen den Besitzer einer Sache nennen. Beim Übersetzen wird esse zu „haben, besitzen“, der lateinische Dativ wir …

**G-B1-L21-G3S**
- alt: Meist gibt der Genitiv der Zugehörigkeit den Besitzer einer Sache an. In Verbindung mit unpersönlichem est drückt der Genitiv der Zugehörigkeit aus, dass es die Aufgabe, …
- neu: Normalerweise sagt der Genitiv der Zugehörigkeit, wem eine Sache gehört. Steht er mit unpersönlichem est, bedeutet das: Es ist jemandes Pflicht, Aufgabe, Eigenart oder (K …

**G-B3-L51-G1S**
- alt: KOMPARATIV: Er dient in der Regel zum Vergleich zweier Personen oder Sachen (mit quam = 'als'). Fehlt eine zweite Person oder Sache zum Vergleich, wird der Komparativ übe …
- neu: KOMPARATIV: Normalerweise vergleicht man damit zwei Personen oder Sachen (quam = „als“). Fehlt der Vergleichspartner, setzt man „recht“, „ziemlich“ oder „(all)zu“ vor den …

**G-B3-L55-G1S**
- alt: Das Gerundium kann zunächst mit dem substantivierten Infinitiv übersetzt werden. Gerade im Genitiv bietet sich aber oft der Infinitiv mit 'zu' an. Oft kann das Gerundium …
- neu: Zuerst übersetzt du das Gerundium mit einem substantivierten Infinitiv. Beim Genitiv klingt oft der Infinitiv mit „zu“ besser. Auch ein Substantiv ist möglich: studium vi …

**G-B3-L56-G2S**
- alt: Auch der Konjunktiv Präsens kann im Hauptsatz einen Wunsch ausdrücken, der sich auf die Gegenwart bezieht; der Sprecher denkt dann, dass dieser Wunsch erfüllbar ist. Man …
- neu: Auch mit dem Konjunktiv Präsens kann ein Hauptsatz einen Wunsch ausdrücken; er bezieht sich auf die Gegenwart und gilt dem Sprecher als erfüllbar, daher „erfüllbarer Wuns …

**G-B3-L64-G1S**
- alt: Nach unpersönlichem fit ('es geschieht') bzw. factum est ('es geschah') folgt ein ut-Satz im Konjunktiv. …
- neu: Auf unpersönliches fit („es geschieht“) oder factum est („es geschah“) schließt sich ein ut-Satz mit Konjunktiv an. …

**G-B3-L62-GF**
- alt: Das Gerundivum ist ein Verbaladjektiv; es drückt denselben Sachverhalt aus wie das Gerundium (Verbalsubstantiv). Es wird mit dem Signal -nd- und den Endungen der a- und o …
- neu: Das Gerundivum ist ein Verbaladjektiv und meint dasselbe wie das Gerundium (Verbalsubstantiv). Sein Signal ist -nd-, die Endungen sind -us, -a, -um wie bei den Adjektiven …

## Fachliche Zweifel / Hinweise
Siehe Feld „hinweis“ in der JSON-Datei (15 Schritte). Wichtigste Punkte:
- G-B1-L02-G2F: Original-Klammer „Sg. Modus“ als „Singular: Modus“ übernommen; fachlich unauffällig, aber sprachlich ungewöhnlich.
- G-B1-L09-G2S: Im Original steht beim Lerntipp „Ort (Wo?) -> Dat.“ (gemeint ist der deutsche Kasus). In regel_neu ist das getrennt: lateinisch Ablativ, deutsch Dativ/Akkusativ. Bitte fachlich gegenlesen.
- G-B1-L14-G2F: Der Satz „Zählung der Absätze setzt mit 3. fort“ ist eine Layout-Notiz aus dem Buch und für Kinder kaum sinnvoll; sinngemäß übernommen, könnte gestrichen werden.
- G-B1-L20-G2F: Original: „Der Nominativ kommt nicht vor, der Genitiv nur selten.“ sinngemäß übernommen.
- G-B1-L21-G2F: eo, is, ii stehen im Buch ohne Längenzeichen; wie im Original ohne Zeichen belassen.
- G-B1-L22-G1S: Der Text verweist auf einen Beispielsatz (incenderant / fūgit), der nur im Feld buchbeispiele steht, nicht im Regeltext; Verweis sinngemäß beibehalten.
- G-B1-L24-G2S: Der Text bezieht sich auf ein Buchbeispiel (Amulius / Rhea Silvia: audīverit, aget); es ist im Regeltext nur angedeutet und wurde so belassen.
- G-B3-L51-G2Fa: Der Einleitungssatz („hier: ungerecht, grausam“) verweist auf ein Einstiegsbeispiel des Buchs, das im Regeltext fehlt; unverändert sinngemäß übernommen.
- G-B3-L52-G1F: Die Sternchenwörter (māgnopere, valdē, paulum) verweisen auf die Buchtabelle; die Tabelle selbst steht nicht im Regeltext.
- G-B3-L53-GS-F: Die Kürzel S (Satzlehre) und F (Formenlehre) aus dem Original wurden beibehalten; „PC“ (Participium coniunctum) wird im Regeltext nicht erklärt, bitte prüfen, ob es hier schon eingeführt ist.
- G-B3-L53-WHF: Reine Übersichtstabelle (Partizip - Deklination - Zeitverhältnis) in Satzform; Fachbegriffe unvermeidbar gleich.
- G-B3-L58-G2F: Beschreibt nur den Inhalt einer Tabelle (Tempora und Hilfsformen); Fachbegriffe unvermeidbar gleich.
- G-B3-L61-WHS: Übersichtstext zu Genitiv- und Ablativfunktionen mit Beispielübersetzungen; Fachbegriffe und Beispiele unvermeidbar gleich, Satzbau ist neu.
- G-B3-L63-GESCHAFFT: Reine Übersichtsliste aus Lateinbeispielen mit Übersetzungen; eine stark abweichende Formulierung ist hier kaum möglich, Übersetzungen wurden leicht variiert (z. B. „Mir gehören viele Bücher“).
- G-B3-L67-GESCHAFFT: Reine Übersichtsliste von Fachbegriffen (Tempus - Funktion); nur die Satzgliederung ist eigen, die Fachbegriffe müssen gleich bleiben.

## Weitere Anmerkungen
- Die Übersetzungen einzelner Buchbeispiele wurden dort leicht umformuliert (z. B. „Mir gehören viele Bücher“ für Dativus possessivus; „siegt mit Hilfe von Waffen“), um die Überschneidung zu senken; Sinn gleich, bitte stichprobenartig gegenlesen.
- Fachliche Inhalte, Ausnahmen, Merkhinweise, Verweise (L-/Ü-Angaben) und alle lateinischen Beispiele blieben erhalten. Die Buch-Lerntipps sind als „Merke“ weitergeführt.
- Einige Originale sind sehr kurz oder reine Übersichten (z. B. B3 L53 WHF, L63/L67 Geschafft); dort ist nur die Satzgliederung eigen.
