# -*- coding: utf-8 -*-
"""Druckpruefliste F8: 1787/1788 (vollstaendig) + korrekturen_offen.md Abschnitt "Feinarbeit 9" + B3 L63 S.126.
Schreibt bestand/druckpruefliste_f8.json und .md"""
import json, re
B = '/home/claude/latein/bestand/'
ALLG_B1 = 'Seite, Spalte, Zeile, Druckzeichen und abweichende App-Fassung getrennt dokumentieren; bei unlesbarem Zeichen offen lassen; Makron (ī), Breve (ĭ), Punkt (i) und Betonungsakzent unterscheiden.'
ALLG_B2 = 'Seite, Spalte, Zeile, Druckzeichen und abweichende App-Fassung getrennt dokumentieren; bei unlesbarem Zeichen offen lassen; Legende, Randkästen und Tabellen neben dem Fließtext mitprüfen.'

E = []
def eintrag(kennung, band, seite, seite_sort, anker, abschrift, erwartet, festhalten, quelle):
    E.append(dict(kennung=kennung, band=band, seite=seite, _s=seite_sort, suchanker=anker, abschrift=abschrift, erwartet=erwartet, festhalten=festhalten, quelle=quelle))

# ---------------- Band 1 ----------------
eintrag('G-B1-L04-G2F', 1, 'S.188–189', 188,
 ['Kons. Konj. (ī): cupĕre', 'cupĕre, cupiō → kons. Konj. (ī)', 'cupi-t', 'cupi-ō', 'cupi-u-nt', 'cupe!', 'cupi-te!', 'Vergleich mit colō, Imperativtipp, Übersicht aller fünf Verbtypen'],
 'Im alten Regeltext (regel_alt) vier (ī)-Treffer, in Fassung 7 drei ausgeschriebene bzw. geklammerte ī-Etiketten im Regeltext plus Tabellen (Feld formen: Titel „Kons. Konj. (ī): cupĕre – ‚wünschen‘“, Zeile „cupĕre, cupiō → kons. Konj. (ī)“). In Fassung 8 steht im Regeltext „konsonantische Konjugation mit kurzem i“; formen und regel_alt unverändert.',
 'Soll „konsonantische Konjugation mit kurzem i“, cupĕre, cupiō, cupit, cupiunt, cupe!, cupite! Kurzes i vor -te, kein zweites i. audīre zum Vergleich mit langem ī.',
 'Ein gedrucktes bloßes i oder ĭ nicht zu ī normalisieren. ' + ALLG_B1,
 '1787; korrekturen_offen.md Feinarbeit 9 (B1 L04 G2 F); ChatGPT 1766')
eintrag('G-B1-L07-G1F', 1, 'S.194', 194,
 ['Randhinweis „fīli-us, Gen. fīli-ī“', '„Doppel-ī“ prüfen, insbesondere „Doppel-i“ ohne Makron als mögliche Lesart'],
 'Hier geht es um fīlius, nicht um cupere/capere. Die Vorlage spricht von „Doppel-ī“ (korrekturen_offen F9: ChatGPT 1766 hält ein zweifaches langes ī für falsch); die Formen stehen unverändert als fīli-us, fīli-ī.',
 'Soll fīli-ī = fīliī, Stammende kurz, Genitivendung lang. Die F7-Erklärung ist richtig. Keine Korrektur zu fīlīī.',
 ALLG_B1, '1787; korrekturen_offen.md Feinarbeit 9 (B1 L07 G1 F); ChatGPT 1766')
eintrag('G-B1-L13-G1F', 1, 'S.208', 208,
 ['Kasten „Beachte die Betonung“', 'vocāvimus, audīvimus, monuimus', 'vocāvērunt, audīvērunt, monuērunt'],
 'Kasten „Beachte die Betonung“ mit vocāvimus, audīvimus, monuimus und vocāvērunt, audīvērunt, monuērunt. Der Regeltext (F8) sagt: i von -imus kurz, Betonung auf der drittletzten Silbe (cā, dī, nu), in -ērunt das lange ē betont.',
 'Soll Betonung cā, dī, nu bzw. jeweils ē in -ērunt. Das i von -imus ist kurz und steht in der vorletzten Silbe. „Endsilbe kurz“ war ein Problem des Vorschlags, nicht als Druckfehler belegt. Die Aussage zu -imus (kurzes i) ist Ergänzung nach der Quantitätsregel.',
 'Akzente je Wort getrennt vom Längenzeichen erfassen. ' + ALLG_B1, '1787; Vorschlag F10 (hinweis)')
eintrag('G-B1-L21-G2F', 1, 'S.226', 226,
 ['eo, is, ii', 'Mehrdeutig sind eo, is, ii (im Buch ohne Längenzeichen gedruckt)'],
 'Regeltext: „Mehrdeutig sind eo, is, ii (im Buch ohne Längenzeichen gedruckt)“; Tabelle īre – Perfekt mit i-ī, īstī, i-it, i-imus, īstis, i-ērunt, Infinitiv Perfekt īsse.',
 'Unverändert wie gedruckt, ohne Längenzeichen und im Text gekennzeichnet (ChatGPT 1758: ok).',
 'Prüfen, ob eo, is, ii im Druck tatsächlich ohne Längenzeichen stehen. ' + ALLG_B1, 'korrekturen_offen.md Feinarbeit 9 (B1 L21 G2 F)')
eintrag('G-B1-L23-G1F', 1, 'S.231', 231,
 ['Tabellenkopf „kons. Konj. (ī) (capere – „fangen“) (Futur I)“', 'capiam, capiēs, capiet, capiēmus, capiētis, capient'],
 'Tabellenkopf „kons. Konj. (ī) (capere – „fangen“) (Futur I)“ (Feld formen), Reihe „capiam, capiēs, capiet, capiēmus, capiētis, capient“. Im Regeltext (F8): „konsonantische Konjugation mit kurzem i“; Satz „capere bildet das Futur mit kurzem i im Stamm, etwa capiam“.',
 'Reihe behalten, Kopf „mit kurzem i“. Kontrolliere insbesondere capiēs (i kurz, ē lang), nicht capīēs.',
 ALLG_B1, '1787; korrekturen_offen.md Feinarbeit 9 (B1 L23 G1 F); ChatGPT 1766')

# ---------------- Band 2 ----------------
eintrag('W-B2-L47-19', 2, 'S.180, Position 12 (unter W-B2-L47-18)', 180,
 ['Rōmānī Caesarī ultrō honōribus afficiunt.', 'Verb und deutscher Satz abgleichen'],
 'buch_latein und stichwort beide „Rōmānī Caesarī ultrō honōribus afficiunt.“, buch_deutsch „Die Römer erweisen Caesar freiwillig Ehren.“; am_druck_pruefen „Kasus Caesarī/Caesarem“, keine_kasusaufgabe = true (Quellzeile unverändert).',
 'Bei afficiunt und gemeinter Ehrung Caesars „Rōmānī Caesarem ultrō honōribus afficiunt.“ Person im Akkusativ, Ehrung im Ablativ. Der deutsche Dativ erklärt keine lateinische Dativform. Bei anderem Verb neu bewerten. Bis zur Klärung keine_kasusaufgabe beibehalten. Empfehlung bei bestätigter Druckabweichung: Original dokumentieren, Lernfassung separat korrigieren.',
 'Auch Verb und deutschen Satz abgleichen. ' + ALLG_B1, '1787; korrekturen_offen.md Feinarbeit 9 (B2 L47)')
eintrag('G-B2-L27-G1F', 2, 'S.188', 188,
 ['kons. Konj. (ī) Präsens Passiv', 'capior, caperis, capitur, capimur, capiminī, capiuntur', 'agī, capī'],
 'Tabelle „kons. Konj. (ī) Präsens Passiv“ (Feld formen) mit capior, caperis, capitur, capimur, capiminī, capiuntur; Infinitive agī, capī. Regeltext F8 ohne (ī)-Bezeichnung.',
 'Formen so lassen. Klassenname „mit kurzem i“. Das lange -ī in capī ist die Infinitivendung.',
 ALLG_B2, '1788')
eintrag('G-B2-L27-G2F', 2, 'S.190', 190,
 ['agēris ↔ agēris (Randhinweis)', 'agĕris / agēris', 'caperis / capiēris'],
 'Fassung 7: „agēris ↔ agēris“; im Vorschlag war an erster Stelle „agěris“ gesetzt (Hatschek U+011B); Fassung 8: agĕris (Breve U+0115) und agēris im Regeltext.',
 'Präsens ageris bzw. agĕris, Futur agēris. ĕ ist U+0115, ě (U+011B) ist kein Breve; ebenso in L48. Abgleich mit caperis/capiēris. Deutsche Bauform präzise: „Präteritum von werden + Partizip II“ bzw. „Präsens von werden + Partizip II + werden“.',
 ALLG_B2, '1788')
eintrag('G-B2-L29-G1S', 2, 'S.195', 195,
 ['Randhinweis prīmus/ūnus „immer ein als“'],
 'Randhinweis zu prīmus/ūnus im Alttext: „immer ein als“. Fassung 8: „Bei prīmus und ūnus passt oft „als Erster“ oder „als Einziger“.“',
 'Als häufige Übersetzung lehren, nicht als Zwang.',
 ALLG_B2, '1788')
eintrag('G-B2-L29-G2F', 2, 'S.196', 196,
 ['cum mīlle mīlitibus', 'cum duōbus mīlibus mīlitibus', 'duo mīlia trecentī undēsexāgintā mīlitēs', 'nōn-gentēsimus / nongentēsimus'],
 '„cum mīlle mīlitibus“, „cum duōbus mīlibus mīlitibus“ (so im Regeltext, Buchform unverändert), „duo mīlia trecentī undēsexāgintā mīlitēs“. Bei 900 steht im Regeltext „nōn-gentēsimus“ (Tabellenzelle: „nongentēsimus“).',
 'Erste und dritte Gruppe belassen. Bei genau 2000 bevorzugtes Schulmuster „cum duōbus mīlibus mīlitum“ (ChatGPT 1781/1788; klassisch nach substantivischem mīlia der Genitiv). Bitte Endung -um/-ibus und mögliche Alternativangabe prüfen. 900: Regel „nōn-gentēsimus“ gegen Tabellenzelle „nongentēsimus“ auf Makron und Trennstrich prüfen.',
 ALLG_B2, '1788; 1781; korrekturen_offen.md (L29 G2 F, S.197: so gedruckt)')
eintrag('G-B2-L32-G2S', 2, 'S.203–204', 203,
 ['Philosophus rogātus adulēscentēs docuit.', 'PC ohne direktes Bezugswort', 'Ü7'],
 '„Philosophus rogātus adulēscentēs docuit.“; Regeltext F8: „bezieht sich rogātus auf Philosophus. Fehlt ein ausdrückliches Bezugswort, erschließe es aus dem Zusammenhang.“ Die sieben PC-Schritte stehen jetzt nur noch in G-B2-L32-GESCHAFFT.',
 'Philosophus ist Bezugswort von rogātus; das Beispiel zeigt kein fehlendes Bezugswort. Den tatsächlichen Ü7-Beleg getrennt erfassen. Wo steht „PC ohne direktes Bezugswort“, und welches Beispiel gehört zu Ü7?',
 ALLG_B2, '1788; 1781')
eintrag('G-B2-L32-GESCHAFFT', 2, 'S.204', 204,
 ['Carneadēs ab Athēniēnsibus missus in urbem Rōmam vēnit.'],
 '„Carneadēs ab Athēniēnsibus missus in urbem Rōmam vēnit.“ mit den sieben PC-Schritten.',
 'missus gehört zu Carneadēs, ab Athēniēnsibus benennt den Urheber. Prüfen, ob die sieben Schritte nur einmal gedruckt und doppelt zugeordnet sind (in der App nur einmal ausführen).',
 ALLG_B2, '1788; 1781')
eintrag('G-B2-L36-G1F', 2, 'S.211', 211,
 ['kons. Konjugation (ī)', 'Moduszeichen -re-', 'caperem, caperēs, caperet, caperēmus, caperētis, caperent'],
 'Regeltext F7 „kons. Konjugation (ī)“ (F8: „mit kurzem i“), „Moduszeichen -re-“, Reihe „caperem, caperēs, caperet, caperēmus, caperētis, caperent“ (Tabellen in formen mit (ī) unverändert).',
 'Kurzes i in capiō, e in caperem. Formenreihe richtig. -re-/-rē- nach Form unterscheiden.',
 ALLG_B2, '1788; 1782')
eintrag('G-B2-L37-G1S', 2, 'S.215', 215,
 ['in der Regel … Perfekt (hier: cōnspēxit)', 'gesehen hatte', 'cum (prīmum)/ubī (prīmum)/ut (prīmum)', 'cum ad puellam accēdēbat'],
 'Alttext: „in der Regel … Perfekt (hier: cōnspēxit)“, „gesehen hatte“, „cum (prīmum)/ubī (prīmum)/ut (prīmum)“, außerdem „cum ad puellam accēdēbat“. Der cōnspēxit-Satz fehlt in buchbeispiele.',
 'Vollständigen Satz mit cōnspēxit und zugehörige Subjunktion aufnehmen. Gilt die Aussage nur für „sobald“? Für wiederholtes Geschehen ist das Imperfekt im Beispiel plausibel. Kein genereller Perfektzwang.',
 'Keine Satzergänzung als Buchbeleg ausgeben, solange der Satz nicht am Druck gelesen ist. ' + ALLG_B2, '1788; 1782')
eintrag('G-B2-L38-G1S', 2, 'S.217', 217,
 ['orāvērunt (Regel)', 'Crētēnsēs rēgem ōrāvērunt, ut ā Mīnōtaurō servārentur.', 'nē … parceret', 'adeō / tantus'],
 'Regel (Alttext) „orāvērunt“, Beispiel „Crētēnsēs rēgem ōrāvērunt, ut ā Mīnōtaurō servārentur.“ Der Satz zu „nē … parceret“ steht im Regeltext als Fragment (regel_offen: fragment).',
 'ōrāvērunt zu ōrāre ist richtig. „nē … parceret“ vollständig mit regierendem Verb, Dativobjekt falls vorhanden und deutscher Übersetzung suchen; nur bei Aufforderung sinngemäß „dass er … nicht schonen solle“. Prüfen, ob adeō nur im Merkteil neben tantus steht. Beide als mögliche Signale zulässig; Folge verneint: ut nōn.',
 ALLG_B2, '1788; 1782')
eintrag('G-B2-L43-GS', 2, 'S.228', 228,
 ['Iocastā amante Oedipūs abdūcitur', 'nicht Teil des Satzes', 'niemals wörtlich oder als Relativsatz'],
 'Alttext: „Iocastā amante Oedipūs abdūcitur“, „nicht Teil des Satzes“, „niemals wörtlich oder als Relativsatz“. Fassung 8 ohne das Pauschalverbot.',
 'Das Bezugswort hat keine eigene Funktion im Restsatz. Hier Adverbialsatz empfehlen, konzessive Lesart kontextabhängig. Bezieht sich die Definition ausdrücklich auf den Typ mit Partizip? Der nominale Typ folgt in L44.',
 ALLG_B2, '1788; 1783')
eintrag('G-B2-L45-G1S', 2, 'S.231', 231,
 ['tritt in der Regel in Nebensätzen auf'],
 'Alttext: „tritt in der Regel in Nebensätzen auf“; erst Präsens/Gleichzeitigkeit. Fassung 8: „Hier lernst du den Konjunktiv Präsens in Nebensätzen kennen.“',
 'Prüfen, ob ein einschränkender Kontext voransteht. Für die App „in den hier geübten Nebensätzen“. Hauptsätze sind möglich.',
 ALLG_B2, '1788; 1783')
eintrag('G-B2-L45-G2Sa', 2, 'S.232', 232,
 ['tritt in der Regel in Nebensätzen auf', 'Perfekt/Vorzeitigkeit'],
 'Alttext wie G1S, jetzt Perfekt/Vorzeitigkeit. Fassung 8: „In den hier geübten Nebensätzen zeigt der Konjunktiv Perfekt, dass etwas vorher geschehen ist.“',
 'Wie G1S: einschränkender Kontext davor? „In den hier geübten Nebensätzen“; Hauptsätze möglich.',
 ALLG_B2, '1788; 1783')
eintrag('G-B2-L45-G2F', 2, 'S.232', 232,
 ['-eri- in der Tabelle', '-eris/-erimus/-eritis', 'vocāv-erim / vocāv-erō'],
 'Regeltext: Konjunktiv Perfekt -eri-; Vorsicht vocāv-erim (Konjunktiv Perfekt) und vocāv-erō (Futur II).',
 'Länge bei -eris/-erimus/-eritis in der Tabelle abgleichen. Ohne Quantitätszeichen unterscheidet sich im Aktiv nur die erste Person Singular (-erim gegenüber -erō) eindeutig.',
 ALLG_B2, '1788 (Zusatz zu L45); 1783')
eintrag('G-B2-L46-G1F', 2, 'S.234', 234,
 ['unmittelbarer Nähe des Sprechers (bei iste)'],
 'Alttext: iste zeige auf Nahes „in der unmittelbaren Nähe des Sprechers“. Fassung 8: iste zeigt oft auf etwas bei deinem Gegenüber; kann abwertend klingen.',
 'Als typischen Bezug das Gegenüber (Angesprochenen) nennen, Abwertung möglich; nicht den Sprecher.',
 'Prüfen: Sprecher oder Angesprochener? ' + ALLG_B2, '1788; 1783')
eintrag('G-B2-L47-G2S', 2, 'S.236', 236,
 ['immer im Konjunktiv (indirekte Fragen)'],
 'Alttext: indirekte Fragesätze stehen „immer im Konjunktiv“. Fassung 8: „Im Lateinischen stehen sie im Konjunktiv.“',
 'Als Grundregel im Schulkontext ohne „immer“.',
 ALLG_B2, '1788; 1783')
eintrag('G-B2-L48-WH2F', 2, 'S.237', 237,
 ['kons. und kons. (ī)', 'Moduszeichen -rē', 'ag-e-re-t, ag-e-rē-tur; cape-re-t, cape-rē-tur', 'agĕris <-> agēris', 'capere, capiō, cēpī, captum'],
 'Alttext: „kons. und kons. (ī)“, „Moduszeichen -rē“, „ag-e-re-t, ag-e-rē-tur; cape-re-t, cape-rē-tur“, „agěris <-> agēris“ (mit Hatschek U+011B in regel_alt), Stammformen „capere, capiō, cēpī, captum“. Fassung 8: Regeltext mit „kurzes i“, -rē bzw. -re-, agĕris/agēris.',
 'Stammformen und Tabellenbeispiele behalten. Kurzes i als Klassenmerkmal. -rē- als Grundzeichen ist mit Kürzung vor -t vereinbar, kein Anlass für pauschale Korrektur aller Formen. In der App beide Varianten zeigen. Präsens agĕris gegenüber Futur agēris.',
 ALLG_B2, '1788; 1783')

# ---------------- Band 3 ----------------
eintrag('W-B3-L63-12', 3, 'S.126, Position 11', 126,
 ['cūrāre / dare / suscipere / trādere', 'geschweifte Klammer „(m. Gerundivum im Akk.)“', 'lassen / geben / auf sich nehmen / übergeben'],
 'Eine Buchzeile mit vier lateinischen Verben (kursiv) und Klammer-Zusatz „(m. Gerundivum im Akk.)“; deutsche Entsprechungen untereinander (lassen, geben, auf sich nehmen, übergeben), eingerückt, ohne Fettdruck. Zeilenzählung als 1 Zeile. Bestand: lemma_id L-curare plus weitere_lemma_ids L-dare, L-suscipere, L-tradere; gemeinsamer_hinweis „mit Gerundivum im Akkusativ“; bedeutung_je_lemma: curare lassen, dare geben, suscipere auf sich nehmen, tradere übergeben.',
 'Die Klammer „(m. Gerundivum im Akk.)“ gilt für alle vier Verben; die Zuordnung der deutschen Bedeutungen zu den lateinischen Verben in der Reihenfolge der Zeilen. Quellzeile bleibt unverändert.',
 'Ob die geschweifte Klammer alle vier Verben umfasst, der Klammertext genau „(m. Gerundivum im Akk.)“ lautet, die vier deutschen Bedeutungen in derselben Reihenfolge stehen und ob eine Zuordnung je Verb im Druck sichtbar ist. ' + ALLG_B1, 'Auftrag Feinarbeit 10 (Sammelzeile); feinarbeit9_protokoll.md C3')

E.sort(key=lambda e: (e['band'], e['_s'], e['kennung']))
for n, e in enumerate(E, 1):
    e['nr'] = n; del e['_s']
json.dump(E, open(B + 'druckpruefliste_f8.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
md = ['# Druckprüfliste Fassung 8 (13.12.2026)', '',
      'Zusammengeführt aus ChatGPT 1787/1788 (Druckprüfliste, vollständig), korrekturen_offen.md Abschnitt „Feinarbeit 9“ und Band 3 Lektion 63 Seite 126 (Sammelzeile). Sortiert nach Band und Seite, durchnummeriert. Der Druck selbst wurde nicht eingesehen; „Abschrift“ meint den Bestand (lernziele.json, woerter.json), „erwartet“ den fachlichen Sollstand laut ChatGPT. Stellen: %d.' % len(E), '',
      '| Nr | Kennung | Band | Seite |', '|---|---|---|---|']
for e in E: md.append('| %d | %s | %d | %s |' % (e['nr'], e['kennung'], e['band'], e['seite']))
for e in E:
    md += ['', '## %d. %s (Band %d, %s)' % (e['nr'], e['kennung'], e['band'], e['seite']), '',
           '- **Suchanker:** ' + '; '.join('„%s“' % a if not a.startswith('„') else a for a in e['suchanker']),
           '- **Laut Abschrift:** ' + e['abschrift'],
           '- **Fachlich erwartet:** ' + e['erwartet'],
           '- **Am Druck festhalten:** ' + e['festhalten'],
           '- **Quelle:** ' + e['quelle']]
open(B + 'druckpruefliste_f8.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(len(E), 'Stellen;', {b: sum(1 for e in E if e['band'] == b) for b in (1, 2, 3)})
