# Versuch: freie Übersetzungen ohne KI-Modell prüfen – Teil A (Sätze, Variantenvorlagen, Vergleichsprogramm)

Stand 13.12.2026. Arbeitsordner: `/home/claude/ergebnisse/versuch_varianten/`. Maßgebliche Bestandsdateien wurden nur gelesen, nicht verändert.
Der zweite Helfer bekommt **nur** `nur_latein.json` (30 Sätze, keine Lösungen). Ich habe keine Schülerantworten geschrieben; die maschinellen Selbsttests unten erzeugen ihre Eingaben ausschließlich aus den Vorlagen (Varianten, Ein-Zeichen-Fehler, Wortstreichung, Fremdsatz).

## 1. Vorgehen
1. Bestand gelesen: `lemmata.json` (1272 Lemmata, `erste_einfuehrung.lektion` = global gezählte Lektion 1–68), `lernziele.json` (Grammatikschritte je Lektion), `niveau_je_lektion.md`. Grenze je Stufe: Lektion 10 / 35 / 60.
2. 30 eigene Sätze geschrieben (10 je Stufe; lateinische Wortzahl: Stufe 1 = 4–7, Stufe 2 = 7–10, Stufe 3 = 10–14). Eigennamen: keine verwendet (`worthilfen` in `nur_latein.json` daher leer). Längenzeichen wie im Bestand.
   - Stufe 1 (bis L10): Präsens, Imperativ, Fälle, Präpositionen, Personalpronomen, is/ea/id, licet+Dativ+Infinitiv. Bewusst **keine** Adjektive (erst L11), kein Perfekt (L13).
   - Stufe 2 (bis L35): Passiv Präsens/Perfekt, AcI (gleich-/vorzeitig, mit Passivinfinitiv), PPP/PPA als Participium coniunctum, postquam, Relativsatz, Futur I/II.
   - Stufe 3 (bis L60): Abl. abs. (PPP und PPA), ut-final, cum+Konjunktiv, Irrealis der Vergangenheit, indirekte Frage, Gerundium (L55, Abl. mit Akk.-Objekt), Optativ, Deponens + AcI, quīdam, nē nach Fürchten, AcI Futur, Konzessivsatz.
3. Wort-/Grammatikkontrolle per Skript (`skripte/bauen_saetze.py`): Jede Wortform ist von mir einem Lemma zugeordnet (Spalte `wortnachweis`, mit Bestimmung der Form). Das Skript prüft (a) dass jedes Wort des Satzes im Nachweis steht, (b) dass das Lemma in `lemmata.json` existiert und `erste_einfuehrung.lektion` ≤ Grenze ist (Wortart-Filter bei cum, ut, in, hic), (c) dass jeder genannte Grammatikschritt in `lernziele.json` steht und ≤ Grenze liegt. Ergebnis: **0 Verstöße**, höchste Lektion je Satz in `saetze.json` ablesbar (z. B. S3-04 audēre L60, S3-07 quīdam L60). Einschränkung: Der Bestand hat keine Formentabelle je Wortform; die Form→Lemma-Zuordnung ist meine Handarbeit, das Skript prüft nur Lemma + Lektion.
4. Grammatik zweimal geprüft: (1) beim Schreiben, (2) in einem zweiten Durchgang Wort für Wort anhand der Bestimmungen im `wortnachweis` (Kasus/Numerus/Person/Tempus/Modus, Kongruenz, Zeitverhältnis, Zeitenfolge). Änderungen aus der Prüfung: erster Entwurf von S3-06 verworfen (inhaltlich holprig, `nē` falsch gesetzt, ersetzt durch `Utinam fīlius meus nunc domī esset …`); in S3-09 `scīvit` zu `sciēbat` (Sinn „wusste“). Der zweite Durchgang fand darüber hinaus keinen Fehler; Zweifel siehe Abschnitt 5.
5. Variantenvorlage (je Satz in `saetze.json` → `vorlage`):
   - `bausteine`: benannte Listen von Alternativen (`"S": ["der Sklave","ein Sklave", …]`), auch verschachtelt (`{Name}` in einer Alternative), optional (`{Name?}`).
   - `muster`: erlaubte Satzbauformen mit `{Baustein}`, Festtext, `<{A} {B} {C}>` = alle Reihenfolgen dieser Bausteine, `@Makro` = Teilmuster mit mehreren Formen (Hauptsatz-/Nebensatzstellung, Perfekt-Klammer, „und“-Anschluss).
   - `kopplung`: Bausteine, die denselben Index wählen müssen (nur S3-09: `der Anführer`↔`er`, `die Anführerin`↔`sie`).
   - Berücksichtigt: bestimmter/unbestimmter/kein Artikel, Buchbedeutungen als Synonyme, Perfekt/Präteritum für lateinisches Perfekt (Imperfekt **nur** Präteritum), Präsens bleibt Präsens, Umstellungen (Vorfeld, Mittelfeld), Konjunktiv I/II-Spielraum in indirekter Rede/AcI, bei PC/Abl. abs./AcI Unterordnung, Beiordnung, Präpositionalausdruck, Partizip/Relativsatz.
   - Bewusst ausgeschlossen: Objekt im Vorfeld bei formgleichem Nominativ/Akkusativ (S1-02: „Die Kinder loben die Eltern“ wäre sinnverändernd).
   - `skripte/zaehle_varianten.py` erzeugt aus jeder Vorlage alle zulässigen Sätze (entdoppelt nach normalisiertem Text) und zählt sie.
6. `vergleich.py`: `pruefe(satz_id, antwort) -> {urteil, treffer_variante, abstand, ms}`.
   - Normalisierung: Kleinschreibung, ß=ss, ae/oe/ue=ä/ö/ü, Satzzeichen weg, Mehrfach-Leerzeichen weg.
   - Vergleich ohne die Varianten aufzuzählen: die Antwort wird gegen die Muster gematcht (Rückverfolgung über Bausteine/Reihenfolgen); die Zahl der erzeugten Varianten ist daher für die Laufzeit unerheblich. Treffer wird als „Anzeige“-Variante zurückgegeben.
   - Tippfehler: Damerau-Editierabstand je Wort, Wörter < 5 Buchstaben exakt, 5–9 Buchstaben 1 Fehler, ≥ 10 Buchstaben 2 Fehler, insgesamt höchstens 2 Fehler je Satz. `fast` = alles richtig bis auf solche Tippfehler.
   - Schutz vor sinnverändernden Kleinstunterschieden: (a) kurze Wörter (< 5) exakt: sah/saß, den/dem, er/sie/es, wir/ihr; (b) **die letzten zwei Buchstaben müssen exakt stimmen** (Kasus-, Numerus-, Personenendungen: Sklave/Sklaven, loben/lobt); (c) jede Änderung an ä/ö/ü ist verboten (wäre/ware, hätten/hatten, könne/kenne, würden/wurden); (d) `sperrliste` je Satz = Gruppen sinnverschiedener Wörter (toren/toten, sollen/sollten, ihren/ihnen, wurde/wurden …): ein Antwortwort, das selbst so ein Wort ist, geht nie als Tippfehler eines anderen durch; (e) zusätzlich leitet die Vorlage solche Paare automatisch aus dem Satzwortschatz ab. Folge: ein Tippfehler in den letzten zwei Buchstaben („Sklavn“) wird `falsch`, nicht `fast`.
   - Tippfehler, der zufällig „ae/oe/ue“ bildet (Fruend, Ldaen), wird zusätzlich in ungefalteter Schreibung verglichen und bleibt `fast`.

## 2. Zahlen: erzeugte Varianten je Stufe (Details `varianten_zahl.csv`, `saetze.json` → `varianten_zahl`)
| Stufe | min | Median | Mittelwert | max |
|---|---|---|---|---|
| 1 (bis L10) | 16 (S1-09) | 204 | 293 | 960 (S1-05) |
| 2 (bis L35) | 64 (S2-09) | 2 160 | 13 659 | 111 744 (S2-04) |
| 3 (bis L60) | 260 (S3-05) | 14 000 | 235 866 | 1 161 216 (S3-08; S3-01: 1 105 920) |

Die Zahlen sind entdoppelt (nach normalisiertem Text); die Obergrenze vor der Entdoppelung ist praktisch gleich (Spalte `obergrenze_ohne_entdoppelung`). Große Zahlen entstehen vor allem durch Unterordnungs-/Beiordnungs-/Präpositionalwege kombiniert mit Synonymen und Reihenfolgen (S2-04, S3-01, S3-08). Die Zahl der Varianten sagt nichts über die Abdeckung freier Schülerformulierungen; sie zeigt nur, dass eine Handliste unmöglich wäre.

## 3. Arbeitsaufwand (Bausteine gezählt)
Mittelwerte je Satz (Summe über 10 Sätze ÷ 10):
| Stufe | Bausteine | Alternativen | Makrozeilen | Musterzeilen | Handzeilen gesamt (Alt.+Makro+Muster) | Spanne Handzeilen |
|---|---|---|---|---|---|---|
| 1 | 3,9 | 13,2 | 0 | 3,6 | 16,8 | 11–21 |
| 2 | 6,9 | 19,5 | 4,2 | 5,2 | 28,9 | 13–53 |
| 3 | 8,2 | 26,1 | 7,4 | 2,8 | 36,3 | 21–58 |

Geschätzte Handarbeit (Formel, **keine Messung**: 0,25 min je Alternative + 0,6 min je Muster-/Makrozeile + 1 min je Baustein): Stufe 1 ≈ 9 min/Satz, Stufe 2 ≈ 17 min/Satz, Stufe 3 ≈ 21 min/Satz, zusammen ≈ 8 Stunden für 30 Sätze, ohne Prüfung der Vorlage am Ergebnis. Ehrliche Einordnung: Das Ausdenken der Varianten (Welche Deutschwege sind zulässig? Konjunktiv I/II? Passiv→Aktiv?) kostet mehr als das Eintippen; mit nachträglicher Korrektur nach echten Schülerantworten (Lücken schließen) wäre pro Satz mit dem Doppelten zu rechnen. Je Handzeile entstehen im Mittel 17 (Stufe 1), 470 (Stufe 2) und 6 500 (Stufe 3) Varianten.
Nicht eingerechnet: Entwicklung des Vergleichsprogramms und seiner Selbsttests (einmalig).

## 4. Selbsttest (`skripte/selbsttest.py`, Ergebnis `selbsttest_ergebnis.json`)
Je Satz alle Varianten oder eine Zufallsstichprobe von höchstens 500 (zusammen 11 600 Prüfungen je Testart); Zufallsstartwert fest.
- Alle erzeugten Varianten → `richtig`, Treffertext = Variante: 11 600 von 11 600.
- Maschineller Ein-Zeichen-Fehler (Vertauschen/Weglassen/Doppeln im Wortinneren, nicht in den letzten zwei Zeichen) → `fast`: 11 578 von 11 600; die 22 Ausnahmen sind Testartefakte mit ß (z. B. „grßoer“ = zwei Fehler) bzw. unsichtbare Vertauschung ß/ss („Grosßtadt“ ergibt `richtig`, weil ß=ss).
- Letztes Zeichen eines Wortes ≥ 5 Buchstaben verändert (Endungs-/Numerusfehler) → nie `fast`/`richtig`: 0 Durchrutscher von 11 600.
- Ein Wort gestrichen (nur, wenn der verkürzte Satz keine zulässige Variante ist) → nie akzeptiert: 0 Durchrutscher von 11 081.
- Variante eines anderen Satzes → immer `falsch`: 0 von 11 600.
- Handgeprüfte Regelbeispiele (keine Schülerantworten): „den Sklaven“ statt „dem Sklaven“ → falsch; „Toten“ statt „Toren“ → falsch; „kenne“ statt „könne“ → falsch; „ware/hatten“ statt „wäre/hätten“ → falsch; „waere/haetten/Buerger/koennen“ → richtig; „deshalb wollte er“ bei weiblichem Subjekt (S3-09) → falsch; „… zu bewachen sollen“ → falsch.
- Laufzeit je Prüfung (reines Python, ein Kern): Mittel 0,12 ms, Median 0,05 ms, 95 % unter 0,53 ms, Maximum 1,8 ms bei 11 600 Prüfungen. Ungünstigster Fall (fast richtige, aber am Satzende falsche Antwort bei S3-01 mit 416 Musterfolgen): Mittel 1,4 ms, Maximum 12,5 ms. Vorlagenaufbau je Satz höchstens 12 ms (einmal je Prozess, beim ersten Aufruf). Erzeugen aller Varianten (nur für das Zählen nötig): bis 10 s (≈ 1,1 Mio. Varianten).

## 5. Eigene Zweifel an der lateinischen Richtigkeit / Stilfragen
Keine Sätze sind meines Erachtens grammatisch falsch; offene Punkte:
- S3-05: `lēgendō librōs antīquōs` (Gerundium Abl. + Akk.-Objekt) folgt der im Buch gelehrten „erweiterten Gerundium“-Form (L55 G2); klassisch wäre das Gerundivum `lēgendīs librīs antīquīs` (erst L62). Grammatisch möglich, stilistisch weniger klassisch.
- S3-04: `scrīptum esset` ist Konj. Plusquamperfekt Passiv (Vorzeitigkeit); die deutschen Entsprechungen „stand/steht/stehe geschrieben“ sind sinngemäß aufgenommen. `audēbat` regulär Imperfekt (Semideponens, Perfekt ausus sum).
- S3-10: `prō captīvīs ōrante` (für die Gefangenen bitten/beten) belegt, aber der Sinn von ōrāre ist im Buchwortschatz nur „beten (zu), bitten“; eine Schülerin könnte „betete für“ wählen (ist als Variante aufgenommen).
- S2-02: `appropinquāre ad portās` (ad+Akk.); klassisch auch Dativ; beide richtig.
- S2-07: Wortfolge `nōn posse dēfendī` (Passivinfinitiv nachgestellt) möglich, nicht die häufigste Folge.
- S2-10: `vēnerīs` ist formgleich mit Konj. Perfekt (erst L45); im sī-Satz auf Stand L35 eindeutig Futur II.
- S3-01: Perfekt `rediit` (neben `redīvit`) klassisch; der Bestand nennt keine Stammformen von redīre.
- S3-07: querī + AcI und eingeschobener Relativsatz hinter `quīdam` sind komplex, aber korrekt.
- S2-06: `opprimere` mit `urbs` und Bedeutung „unterdrückt“ ist holprig; als Buchbedeutung in der Variantenliste.
- S1-08: `amīcīs` gehört zu amīcus **und** amīca; „Freundinnen“ ist daher als richtig aufgenommen (Fall für Schülerrückfrage).

## 6. Entscheidungen und bekannte Lücken des Verfahrens (für die Auswertung wichtig)
- Synonyme laut Buchbedeutung plus Allernächstes: warum/weshalb/wieso; gern/gerne; sofort/sogleich/auf der Stelle; „Bürger“/„Bürgerinnen und Bürger“; „ihr/seine“-Besitzer nur, wo eindeutig. Andere Synonyme (z. B. „Dame“, „Sklavenhalter“, „flitzen“) gelten als falsch.
- Imperfekt → nur Präteritum; Perfekt → Perfekt oder Präteritum. Präsens → nur Präsens (S1-Sätze), Futur I → Futur oder Präsens nur dort, wo ich es aufgenommen habe (S2-10).
- Nicht abgedeckt: Aktiv-Umformungen von Passivsätzen (außer S2-01), freie Umschreibungen („tauchte plötzlich auf“), Zusatzwörter, die nicht im Satz stehen („sofort“ bei fehlendem statim), zwei Sätze in einer Antwort, Ziffern/Abkürzungen.
- Eine ohne Umlautpunkte getippte Antwort („ware“ für „wäre“, „Burger“ für „Bürger“) gilt als falsch; „ae/oe/ue/ss“ ist erlaubt.
- Ein Tippfehler in den letzten zwei Buchstaben eines Wortes wird `falsch` (nicht von Kasus-/Personenfehler unterscheidbar).
- Rückgabe `treffer_variante` ist der erste passende zulässige Satz in Standardschreibweise (korrigierte Fassung bei `fast`); bei `falsch` ohne Vorschlag.
- Die Sperrlisten sind von mir aus der Satzform gedacht; weitere sinnverschiedene Nachbarwörter, die ich nicht vorhergesehen habe, würden bei einem Tippfehler durchrutschen (Risiko ist bei Wörtern ≥ 5 Buchstaben mit gleicher Endung am größten).

## 7. Dateien
`saetze.json` (id, stufe, latein, analyse, musterloesung, vorlage, sperrliste, wortnachweis, grammatik, varianten_zahl, aufwand, zweifel) · `nur_latein.json` (id, stufe, latein, worthilfen; ohne Lösungen) · `varianten_zahl.csv` · `vergleich.py` (`pruefe`) · `protokoll.md` · `selbsttest_ergebnis.json` · `skripte/` (`daten_s1.py`, `daten_s2.py`, `daten_s3.py`, `bauen_saetze.py`, `zaehle_varianten.py`, `selbsttest.py`).
Neu bauen: `python3 -I skripte/bauen_saetze.py && python3 -I skripte/zaehle_varianten.py`; prüfen: `python3 -I vergleich.py S1-01 "Die Herrin gibt dem Sklaven Wein."`
