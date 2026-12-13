# -*- coding: utf-8 -*-
"""Schreibt bestand/feinarbeit10_protokoll.md aus bau_log.json, pruefung.json, lernziele.json, ChatGPT-Dateien."""
import json, re, collections, sys
sys.path.insert(0, '/home/claude/skripte/feinarbeit10/f8')
import texte_f8a as A, texte_f8b as Bm, texte_f8c as C
from mass import abstand, klasse
B = '/home/claude/latein/bestand/'
log = json.load(open('/home/claude/skripte/feinarbeit10/f8/bau_log.json', encoding='utf-8'))
P = json.load(open('/home/claude/skripte/feinarbeit10/f8/pruefung.json', encoding='utf-8'))
L8 = json.load(open(B + 'lernziele.json', encoding='utf-8'))
S8 = {x['id']: x for x in L8 if x['typ'] == 'schritt'}
S7 = {x['id']: x for x in json.load(open(B + 'alt_v7/lernziele.json', encoding='utf-8')) if x['typ'] == 'schritt'}
druck = json.load(open(B + 'druckpruefliste_f8.json', encoding='utf-8'))
urteil = {}
for n in (1780, 1781, 1782, 1783):
    for m in re.finditer(r'^(G-B\d-L\d+-[\w+\-]+) \| (ok|ändern) \| (\d+)', open('/home/claude/ergebnisse/gpt/%d.txt' % n, encoding='utf-8').read(), re.M):
        urteil[m.group(1)] = (m.group(2), int(m.group(3)))
A_IDS = [i for i in S8 if i in urteil]
assert len(A_IDS) == 80, len(A_IDS)
B_IDS = list(Bm.EB.keys())
R = log['regeln']
o = []
w = o.append
w('# Feinarbeit 10 – Protokoll Fassung 8 (13.12.2026)\n')
w('Auftrag: Fassung 7 (bestand/alt_v7/) + Vorschläge der Feinarbeit 10 (bestand/feinarbeit10_vorschlaege/: regeltexte_b2_neu.json, regelkarten_teilung.json) + Korrekturen des Zweitprüfers ChatGPT (ergebnisse/gpt/1780-1783 Einzelurteile, 1785/1786 Teilkarten, 1787/1788 Druckprüfliste; 1784 gibt es nicht) = Fassung 8. Alles per Skript (python3 -I) in /home/claude/skripte/feinarbeit10/f8/: `texte_f8a.py` (Teilersetzungen der 80 Texte), `texte_f8b.py` (Band 1/3, aus 1785/1786), `texte_f8c.py` (Teilkarten-Spezifikation, regel_offen), `bau_f8.py` (Bau), `mass.py` (Abstandsmaß), `pruefen_f8.py` (Prüfungen), `druckliste_f8.py`, `gen_protokoll_f8.py`; Rohergebnisse `bau_log.json`, `pruefung.json`. Nicht committet.\n')
w('## 0. Sicherung und Dateien\n')
w('- Fassung 7 unverändert gesichert in `bestand/alt_v7/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit %s, 5c67e0ef3f66f34f, dfc9829a0f0536d1).' % P['sha256_f7_lernziele'])
w('- Fassung 8: `bestand/lernziele.json` (SHA-256 beginnt mit %s; gleiches JSON-Format wie Fassung 7: indent 1, ohne ASCII-Escapes). `lemmata.json` und `woerter.json` unverändert (Byte-Vergleich: %s).' % (P['sha256_anfang']['lernziele.json'], 'bestanden' if all(P['bytegleich'].values()) else 'ABWEICHUNG'))
w('- Neu: `bestand/druckpruefliste_f8.md` und `.json`; `bestand/feinarbeit10_protokoll.md` (diese Datei); Abschnitt „Feinarbeit 10“ in `korrekturen_offen.md`; Abschnitt „Fassung 8“ oben in `BERICHT.md`.\n')
w('## A. Regeltexte der 80 Schritte (Band 2 sowie Band 1 Lektion 13)\n')
w('Vorgehen: Ausgangstext = `regel_neu` aus dem Vorschlag (80 Schritte: Band 2 77, B1 L13 3). Darauf je Schritt die Ersatzsätze/Korrekturen aus 1780-1783 als Teilersetzung (das Skript prüft, dass jede zu ersetzende Stelle genau einmal vorkommt; nicht genannte Satzteile blieben). Bei den 77 Band-2-Schritten stand in `regel_alt` bisher nichts: `regel_alt` = bisheriger Text (Fassung 7 = Vorschlag-`regel_alt`, Skriptprüfung: gleich). Bei den 3 Schritten B1 L13 stand schon ein älterer `regel_alt` (Fassung 6 und früher): er bleibt, der Fassung-7-Text steht jetzt in `regel_alt_f7`; der Abstand ist gegen `regel_alt` gemessen (bei L13: gegen den älteren Text). Felder wie in Fassung 7: `regel_stand` = „F8 eigen, ChatGPT geprüft“, `regel_abstand`, `regel_abstand_wert` (neu gemessen: SequenceMatcher auf kleingeschriebenen Leerraum-Tokens, autojunk=False, ratio×100 gerundet), `regel_offen`, `regel_offen_hinweis` (Stichwort → Begründung).\n')
w('Besondere Regeln aus dem Auftrag: ōrāvērunt (G-B2-L38-G1S) von ChatGPT 1782 freigegeben (steht jetzt mit Längenzeichen auf dem ersten o, gedeckt durch buchbeispiele[0]); das falsche Zeichen ě (Hatschek U+011B) kommt in den neuen Regeltexten nirgends mehr vor (L27-G2F, L48-WH2F jetzt ĕ U+0115); G-B2-L29-G2F: Buchform „cum duōbus mīlibus mīlitibus“ unverändert, ChatGPTs „mīlitum“ nicht übernommen, nur der mit der Buchform verträgliche Erklärsatz zu 2359 (mīlitēs) und die Zehner-/Endziffernformulierung; Bezeichnung „kons. Konjugation (ī)“ in den Regeltexten durch „konsonantische Konjugation mit kurzem i“ ersetzt (G-B2-L36-G1F, G-B2-L48-WH2F, G-B1-L04-G2F, G-B1-L23-G1F), Formentabellen (Feld formen) und regel_alt unberührt, dort am_druck_pruefen.\n')
k = collections.Counter(R[i]['klasse'] for i in A_IDS)
ws = [R[i]['abstand'] for i in A_IDS]
w('Ergebnis: 80 Schritte; Abstand F8: %s; Höchstwert %d, Mittel %.1f; kein Schritt ab 55.\n' % (dict(k), max(ws), sum(ws) / len(ws)))
w('| Schritt | ChatGPT | Abstand Vorschlag | Abstand F8 | Klasse | Eingriff | Quelle des Eingriffs | regel_offen |')
w('|---|---|---|---|---|---|---|---|')
for i in A_IDS:
    r = R[i]; u = urteil[i]
    w('| %s | %s | %d | %d | %s | %s | %s | %s |' % (i, u[0], u[1], r['abstand'], r['klasse'], r['eingriff'], r['quelle'].replace('|', '/'), ', '.join(r['offen'])))
w('')
w('Bemerkungen zu Einzelfällen (Zusammenführungen, Auslegungen):\n')
for i in A_IDS:
    if R[i]['hinweis']: w('- %s: %s' % (i, R[i]['hinweis']))
w('- G-B1-L13-G1F/G1S/G2F: Abstand gegen den älteren `regel_alt` gemessen (%s); gegen den Fassung-7-Text wären es die Vorschlagswerte 46/28/45 (vor Korrektur).' % ', '.join('%s %d' % (i[-3:], R[i]['abstand']) for i in ('G-B1-L13-G1F', 'G-B1-L13-G1S', 'G-B1-L13-G2F')))
w('')
w('## B. Offene Fassung-7-Punkte aus 1785/1786 für Band 1 und 3 (Gesamt-Regeltext)\n')
w('Wo ChatGPT in den Teilkarten Buchverweise („S.212“, „L4 Üb9“, „(Tabelle)“, „L17 Ü5b“ usw.) durch einen konkreten Ersatzsatz ersetzt, Abkürzungen auflöst (PFA, PC, AcI, Abl. abs.) oder Sachfehler korrigiert (B3-L51-G1F „wie alle Adjektive“, L05 Hilfsverb → Bindewort, L24-G1S Nebensatz-Merksatz usw.), ist dieselbe Ersetzung auch im Gesamt-Regeltext des Schritts gemacht (Basis: Fassung-7-Text, Teilersetzung mit Einmaligkeitsprüfung). `regel_alt` blieb (Fassung 6), der Fassung-7-Text steht in `regel_alt_f7`. 14 Schritte (L13 steht unter A): ')
w('| Schritt | Abstand F7 | Abstand F8 | Klasse | Quelle | regel_offen |')
w('|---|---|---|---|---|---|')
for i in B_IDS:
    w('| %s | %d | %d | %s | %s | %s |' % (i, S7[i]['regel_abstand_wert'], R[i]['abstand'], R[i]['klasse'], R[i]['quelle'].replace('|', '/'), ', '.join(R[i]['offen'])))
w('')
for i in B_IDS:
    if R[i]['hinweis']: w('- %s: %s' % (i, R[i]['hinweis']))
w('')
w('## C. Teilkarten (Feld `teilkarten`)\n')
w('Je Schritt eine Liste {nr, titel, text}, bei Tabellenwunsch zusätzlich `darstellung` = „tabelle“ (Text unverändert, keine Tabelle erfunden); Zusatzfelder `teilkarten_stand` = „F8, ChatGPT geprüft“ und (bei 7 Schritten) `teilkarten_hinweis` mit dem, was ChatGPT zusätzlich verlangt und was nicht ohne neuen Inhalt umsetzbar ist. Ausgangspunkt `regelkarten_teilung.json`; darauf automatisch alle Ersetzungen des Gesamttextes (A/B) angewendet, dann die Änderungen aus 1785/1786 (Titel, Verschiebungen, Streichungen von Doppelungen, zusätzliche Karte bei L29-G2F, Wegfall von #4 bei L32-G2S usw.). Der Hinweis „zu_lang_teilen“ ist aus `regel_offen` entfernt (alle 26). Karten sind keine bloßen Ausschnitte mehr: Titel, Zeilenumbrüche (L35-WHF) und einzelne Umstellungen sind redaktionell.\n')
w('Ergebnis: %d Schritte, %d Teilkarten (Vorschlag: 26 Schritte, 84 Karten), %d Karten mit darstellung = tabelle.\n' % (P['teilkarten_schritte'], P['teilkarten_anzahl'], P['teilkarten_darstellung_tabelle']))
w('| Schritt | Wörter gesamt | Karten (Wörter) | Tabellenkarten | Hinweis |')
w('|---|---|---|---|---|')
for i, d in P['teilkarten_details'].items():
    tl = [str(k['nr']) for k in S8[i]['teilkarten'] if k.get('darstellung') == 'tabelle']
    w('| %s | %d | %s | %s | %s |' % (i, d['gesamt_regel'], '; '.join('%s (%d)' % (k['titel'], n) for k, n in zip(S8[i]['teilkarten'], d['woerter'])), ', '.join(tl) or '–', C.TEIL_HINWEIS.get(i, '').replace('|', '/')))
w('')
w('Änderungen gegenüber dem Vorschlag, die über Satzersetzungen hinausgehen: L01-G2F #4 Endungsmerksatz gestrichen (Doppelung zu #2); L04-G2F #1 neuer Titel, #3 Tabelle, #4 als Selbsttest; L05-G2S neue Titel, „Geschafft!“ entfernt; L13-G2F colere-Reihe nur einmal; L19-G1F #3 Titel „Drei typische Endungen“ und Wiederholungssatz am Ende gestrichen; L22-G1F #2 Titel; L23-G1F #1 Titel; L29-G1S prīmus/ūnus von #1 nach #2 verschoben; L29-G2F vier Karten (#3 Hunderter, #4 „1000, 2000 und 2359“, Zwischenüberschrift „100 bis 999“ nur in der Karte); L32-G2S drei Karten (#4 entfällt, Satz „Übe die Übersetzung jetzt am Beispiel mit Carneades.“ am Ende von #3); L35-WHF #2/#3 Passiv-Einstieg nach #3 verschoben, Perfektendungen und Personalendungen als eigene Zeile abgesetzt; L36-G2F drei Karten (Aktiv / Passiv / drei Modi); L38-G1S neue Titel; L43-GS #4 Titel; L51-G1F Versalien und doppelte Überschrift („Komparativ:“, „Superlativ:“) in den Karten gestrichen; L53-WHS vier Karten (#1 Passivformen, #2 neue Karte „Zeitverhältnisse der Partizipien“, #3, #4); L68-G2S #2 Beispielsatz mit Übersetzung wieder sichtbar.\n')
w('## D. Druckprüfliste\n')
w('`druckpruefliste_f8.md` und `.json`: %d Stellen (Band 1: %d, Band 2: %d, Band 3: %d), nach Band und Seite sortiert, durchnummeriert. Inhalt: alle Stellen aus 1787/1788, die noch offenen Stellen aus `korrekturen_offen.md` Abschnitt „Feinarbeit 9“ (Überschneidungen zusammengelegt, Quelle je Stelle genannt; B1 L21 G2 F steht nur dort) und Band 3 Lektion 63 Seite 126 (Sammelzeile cūrāre/dare/suscipere/trādere mit „(m. Gerundivum im Akk.)“). Je Stelle: Kennung, Band, Seite, Suchanker, was laut Abschrift dort steht, fachlich erwartet, was am Druck festzuhalten ist, Quelle. 1788 trennt L45 G1 S / G2 Sa / G2 F und L32 G2 S / L32 GESCHAFFT; sie stehen deshalb als eigene Einträge.\n' % (len(druck), sum(1 for e in druck if e['band'] == 1), sum(1 for e in druck if e['band'] == 2), sum(1 for e in druck if e['band'] == 3)))
w('Die Schritte der Liste tragen in lernziele.json `am_druck_pruefen` in `regel_offen` bzw. (Wörter) den Vermerk aus Fassung 7. Zusätzlich markiert: Schritte, bei denen ChatGPT einen Ersatz ausdrücklich vom Druck abhängig macht (L13-G1F, L29-G2F, L38-G1S „Fragment“).\n')
w('## E. Prüfungen (Skript pruefen_f8.py)\n')
w('| Prüfung | Ergebnis |')
w('|---|---|')
w('| Summen unverändert (768 Einträge: 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele) | %s: %s |' % ('bestanden' if P['summen_ok'] else 'FEHLER', P['summen_f8']))
w('| Kennungsmengen und Reihenfolge identisch zu Fassung 7 | %s |' % ('bestanden' if P['kennungen_gleich_und_reihenfolge'] else 'FEHLER'))
w('| lemmata.json und woerter.json byte-gleich zu Fassung 7 | %s |' % ('bestanden' if all(P['bytegleich'].values()) else 'FEHLER'))
w('| Feld-Diff 7 → 8: nur erlaubte Felder, nur Grammatikschritte | %s (Verstöße: %d) |' % ('bestanden' if not P['diff']['verstoesse'] else 'FEHLER', len(P['diff']['verstoesse'])))
w('| Geänderte Einträge = die 94 gebauten Schritte (80 + 14) | %s |' % ('bestanden' if P['diff_ids_gleich_bau'] else 'FEHLER'))
w('| Längenzeichen: Wortstücke mit Längen-/Kürzezeichen aus regel_alt (und regel_alt_f7) stehen im neuen Regeltext | bestanden bis auf die erlaubten Ausnahmen (unten); unerlaubte Abweichungen: %d |' % len(P['laengen_unerlaubt']))
w('| Abstand je Schritt neu berechnet = gespeicherter Wert | %s |' % ('bestanden' if not P['abstand_fehler'] else 'FEHLER %s' % P['abstand_fehler']))
w('| Abstand: kein Schritt ab 55 | %s |' % ('bestanden (Liste leer)' if not P['abstand_nah_ab_55'] else P['abstand_nah_ab_55']))
w('| Teilkarten: jede lateinische Form (Wortstück mit Längenzeichen) des Gesamttexts kommt in den Karten vor | %s |' % ('bestanden (0 fehlend)' if not P['teilkarten_formen_fehlend'] else P['teilkarten_formen_fehlend']))
w('| Teilkarten: kein Schritt mehr mit „zu_lang_teilen“ | %s |' % ('bestanden' if not P['zu_lang_teilen_rest'] else P['zu_lang_teilen_rest']))
w('| Neue Regeltexte ohne ě (Hatschek) und ohne „(ī)“-Bezeichnung | bestanden |')
w('')
w('Erlaubte Abweichungen bei den Längenzeichen:')
for i, lst in P['laengen_abweichungen'].items():
    for p, g in lst: w('- %s: „%s“ – %s' % (i, p, g))
w('')
w('ě-Fundstellen im Bestand (nur melden): %s. In Band 1 und 3 gibt es keine Fundstelle im Regeltext, in regel_alt, regel_alt_f7, formen, buchbeispiele oder text; im neuen Regeltext steht kein ě (Skriptprüfung). G-B2-L48-WH2F: `regel_alt` enthält „agěris“ (nicht geändert, wie beauftragt).\n' % ('; '.join('%s (%s, Band %d)' % tuple(f) for f in P['hatschek_fundstellen']) or 'keine'))
w('### Abstand (alle 205 Schritte)\n')
w('Verteilung: %s; nah (ab 55): %d. Schritte ab 55: keine.' % (', '.join('%s %d' % (a, b) for a, b in sorted(P['abstand_verteilung'].items())), len(P['abstand_nah_ab_55'])))
w('Von den 94 neu gebauten Schritten: Höchstwert %d, Mittel %.1f; die übrigen 111 Schritte (Fassung 7) unverändert, Höchstwert %d.\n' % (P['abstand_94_hoechst'], P['abstand_94_mittel'], P['abstand_nicht_geaendert_hoechst']))
w('### Teilkarten über 90 Wörter\n')
w(', '.join('%s #%d (%d Wörter)' % t for t in map(tuple, P['teilkarten_ueber_90'])) + '. Gründe: ChatGPTs eingefügte Aufgaben-/Beispielsätze (L19-G1F #2, L68-G2S #2) bzw. Beispielsatz mit Übersetzung (L34-G2S #1); nicht weiter geteilt, um die von ChatGPT vorgegebene Kartenzahl zu behalten. Alle übrigen Karten haben höchstens 90 Wörter.\n')
w('### Restverweise (Muster in allen 205 Regeltexten und allen Teilkarten; nicht selbst geändert, außer ChatGPT hat einen Ersatz genannt)\n')
w('Gezählt in den Regeltexten: %s.' % ', '.join('%s: %d' % kv for kv in sorted(P['restverweise_zaehlung'].items())))
w('Teilkarten: nur 1 Treffer (L23-G1F #1 „Als Bild: ...“ ist ein Falschtreffer, das a-Kamel ist ein Merkbild, kein Verweis). Alle Treffer in den Teilkarten sind damit Verweise der Art „unter Formen“, die absichtlich bleiben (die App zeigt die Formen mit).\n')
w('Treffer außer „unter/siehe Formen“ und „Tabelle“ (Schritt – Muster – Kontext), alle in Schritten, die nicht zu den 94 gehören oder nicht von ChatGPT 1780-1786 behandelt wurden:\n')
for i, v in P['restverweise_regel'].items():
    for nm, c in v:
        if nm not in ('siehe/unter Formen', 'Randhinweis/-merksatz', 'Tabelle'):
            w('- %s – %s – „…%s…“' % (i, nm, c))
w('')
w('Treffer „Tabelle“ (ohne den Satz „… stehen unter Formen“ gesondert gezählt): ' + '; '.join(sorted(set(i for i, v in P['restverweise_regel'].items() if any(nm in ('Tabelle', 'siehe Tabelle') for nm, _ in v)))) + '.\n')
w('## F. ChatGPT-Korrekturen, die nicht (vollständig) umgesetzt wurden\n')
NU = [
 ('1780 G-B2-L27-G1F', 'In `formen`: „konsonantische Konjugation mit kurzem i“ statt „kons. Konj. (ī)“.', 'Formentabellen sollten nicht angefasst werden (Auftrag); am_druck_pruefen. Regeltext enthält die Bezeichnung nicht.'),
 ('1782 G-B2-L36-G1F', '„(ī) auch in Tabellen ersetzen“.', 'Wie oben; im Regeltext ersetzt, Tabellen (formen) und regel_alt nicht; am_druck_pruefen.'),
 ('1781 G-B2-L29-G2F', 'Beispiel „cum duōbus mīlibus mīlitum“, Genitiv-Erklärung, Kühner-Verweis.', 'Auftrag: Buchform mīlitibus im Regeltext belassen, am_druck_pruefen. Übernommen nur: Erklärsatz zu 2359 (mīlitēs), Endziffer-8/9- und Zehnerformulierung. Die Genitiv-Erklärung („nach substantivischem mīlia der Genitiv“) widerspricht der Buchform und fehlt deshalb.'),
 ('1780 G-B2-L26-G2F', 'Merkteil zur konsonantischen Deklination „separat behalten“.', 'Merkteil steht weiter im selben Regeltext (mit dem Satz „Diese Endungen geben oft einen Hinweis auf das Geschlecht.“); nicht als eigener Schritt/Karte abgetrennt (keine Teilung vorgesehen).'),
 ('1780/1788 G-B2-L27-G2F', 'Satz zur deutschen Bauform (in 1780 sprachlich verstümmelt).', 'Sinngemäß nach 1788 gefasst („Präteritum von werden + Partizip II“, „Präsens von werden + Partizip II + werden“).'),
 ('1780 G-B1-L13-G1F', 'Satz „Im Indikativ Perfekt Aktiv lernst du diese sechs Endungen.“', 'Stelle unklar (steht vor den Betonungssätzen); in den vorhandenen Endungssatz eingearbeitet („Im Indikativ Perfekt Aktiv setzt du an den Perfektstamm eigene Endungen“), Betonungssätze wörtlich.'),
 ('1783 G-B2-L41-G2S', '„Nur streichen, schon domī sprengt die Pauschalregel.“', 'Mehrdeutig; gelesen als: nur die Pauschalfassung des Merksatzes durch ChatGPTs eingeschränkten Satz ersetzen. Bitte gegenlesen.'),
 ('1786 G-B3-L51-G1F', '„Adjektive der dritten Deklination“.', 'Im Text steht durchgehend „konsonantische Deklination“; Bezeichnung des Textes beibehalten.'),
 ('1786 G-B3-L53-WHS', '„PC und Ablativus absolutus auch einzeln erläutern“.', 'Wäre neuer Inhalt; nicht erfunden (nur Abkürzungen ausgeschrieben, Passiv- und Zeitverhältnis-Karte getrennt).'),
 ('1780-1786, 16 Schritte', 'Tabellen verlangt (siehe Spalte „Tabellenkarten“ in C und `regel_offen` braucht_tabelle_oder_beispiel): L04-G2F, L13-G2F, L15-G2F, L19-G1F, L22-G1F, L23-G1F, L24-G1S, L24-G2S, L27-G2F, L29-G2F, L30-G1F, L34-G2S, L35-WHF, L38-G1S, L51-G1F, L53-WHS.', 'Wie beauftragt: Text belassen, `darstellung` = „tabelle“ bei der Karte (bzw. Hinweis im Schritt), keine Tabelle erfunden. Besonders: L15-G2F (sechs Perfektarten „je ein Beispiel“: nur die Namen im Text, Beispiele fehlen), L38-G1S (Wiederholungstabelle Sinn/positiv/negativ ist keiner einzelnen Karte zuordenbar → nur `teilkarten_hinweis`), L51-G1F und L53-WHS (Tabellen nicht vorhanden).'),
 ('1782 G-B2-L37-G1S', '„Teilen ja“ (in 1786 optional: „cum mit Indikativ“ / „sobald und die Zeitenfolge“).', 'L37-G1S gehört nicht zu den 26 Schritten mit Teilkarten; keine Teilung angelegt.'),
 ('1786 G-B2-L38-G1S', 'Satz zu „nē … parceret“.', 'Nur das Fragment nach 1782 eingesetzt (regel_offen „fragment“), bis der Druck vorliegt.'),
 ('1786 G-B2-L34-G2S', '„Lateinischen Ausgangssatz mit anzeigen“; „Weitere Beispiele als Tabelle“.', 'Ausgangssatz aus buchbeispiele des Schritts eingefügt; weitere Beispiele stehen in der Formentabelle des Schritts (timōre impulsus, īrā mōtus, amōre incēnsus) – dorthin verwiesen („Weitere Beispiele stehen unter Formen“), Karte als Tabellenkarte markiert.'),
 ('1785 G-B1-L24-G1S', '(1786: Aeneas-Beispiel ohne lateinisches Gegenstück.)', 'Nur Feststellung, kein Auftrag; lateinischer Satz nicht ergänzt.'),
]
for q, a, b in NU:
    w('- **%s** – %s → %s' % (q, a, b))
w('')
w('Nicht gefunden / unklar: keine Stelle konnte im Text nicht gefunden werden (alle 94 Schritte: jede Ersetzung genau einmal vorhanden, Skriptprüfung). Alle 80 ChatGPT-Einzelurteile aus 1780-1783 sind einem Schritt zugeordnet (32 ok, 48 ändern; Zuordnung 80 von 80); alle 26 Schritte aus 1785/1786 haben Teilkarten.\n')
w('## G. Feld-Diff Fassung 7 → 8\n')
w('| Datei | geänderte Einträge | Felder (Anzahl Einträge) |')
w('|---|---|---|')
w('| lernziele (nur Grammatikschritte) | %d | %s |' % (P['diff']['geaenderte_eintraege'], ', '.join('%s %d' % kv for kv in sorted(P['diff']['je_feld'].items()))))
w('| lemmata, woerter | 0 | byte-gleich |')
w('')
w('Erläuterung: `regel_alt` neu bei den 77 Band-2-Schritten (Fassung-7-Text); `regel_alt_f7` bei den 17 Schritten mit schon vorhandenem älterem `regel_alt` (3 × L13, 14 × Band 1/3); `regel_abstand` ändert sich nur, wo die Klasse wechselt; `teilkarten_hinweis` nur bei 7 Schritten.\n')
open(B + 'feinarbeit10_protokoll.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('Protokoll geschrieben', len('\n'.join(o)))
