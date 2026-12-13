# -*- coding: utf-8 -*-
"""Schreibt bestand/zusatzziele.json und .md (Fassung 9, mit ChatGPT 1798)."""
import json
B = '/home/claude/latein/bestand/'
V = {z['nr']: z for z in json.load(open(B + 'feinarbeit11_vorschlaege/zusatzziele.json', encoding='utf-8'))['ziele']}
G = 'ChatGPT 1798'
A = []  # aufgenommen
A.append(dict(nr=1, kuerzel='FW', bezeichnung='Fremd- und Lehnwörter auf das lateinische Wort zurückführen',
  kennung=['ZZ-B1-L07-FW-1', 'ZZ-B2-L26-FW-1', 'ZZ-B3-L51-FW-1'],
  kann='Das Kind kann ein deutsches oder englisches Fremd- oder Lehnwort auf das zugrunde liegende, schon gelernte lateinische Wort zurückführen, die Grundbedeutung nennen und die Verbindung zur heutigen Bedeutung kurz erklären.',
  stufe=['erkennen', 'anwenden'], ab='Klasse 6, ab Lektion 7 (ChatGPT: „ja“; Freigabe nach tatsächlich gelerntem Wort und Grammatikstand); Band 2 ab L26, Band 3 ab L51 wie im Vorschlag.',
  andockstellen=V[1]['andocken'],
  formate=['Zuordnen: vier bis sechs Fremdwörter links, zugehörige lateinische Lemmata (aus den bisher gelernten) rechts, mit einem überzähligen Lemma; nur eindeutige Familien (ChatGPT: gut).',
           'Ankreuzen: zu einem Fremdwort mit angezeigtem lateinischem Ursprungswort die richtige Bedeutung aus drei Angaben wählen; falsche Freunde (Klasse E) erst nach ihrer Einführung (ChatGPT: gut).',
           'Selbst nennen (ersetzt die Lückenaufgabe des Vorschlags): deutscher Satz mit Fremdwort, der Hinweis auf das Ursprungswort ist ausgeblendet; das Kind nennt das lateinische Lemma und die Grundbedeutung und erklärt kurz die Verbindung. Auswertung als Auswahl aus Lemma-Liste plus Auswahl der Grundbedeutung; die kurze Erklärung zur Zweitprüfung (ChatGPT: die Lücke mit vorgegebenem Ursprung prüft eher Auswahl).'],
  korrekturen_chatgpt=['Format 3 geändert: Hinweis ausblenden, Kind nennt selbst Lemma und Grundbedeutung und erklärt kurz die Verbindung.', 'Direkte Entlehnung, Wortfamilie und bloße Merkhilfe trennen.', 'Englisch einbeziehen.', 'Ableitungen aus dem PPP erst nach Einführung des PPP (G-B2-L30-G1F).'],
  offen=['Brücken-Einstufungen (analyse_bruecken_v2.json) sind ungeprüftes Fachurteil; ChatGPT hat die Brückenetymologien nicht einzeln nachgeprüft (1798, „Offen“).']))
A.append(dict(nr=2, kuerzel='WA', bezeichnung='Wortarten bestimmen und unterscheiden',
  kennung=['ZZ-B1-L07-WA-1', 'ZZ-B2-L26-WA-2'],
  kann='Das Kind kann die Wortart eines lateinischen Wortes bestimmen (Substantiv, Verb, Adjektiv, Adverb, Pronomen, Präposition, Konjunktion/Subjunktion) und bei mehrdeutigen Wörtern nach der Funktion im Satz unterscheiden; Wortart und Satzglied hält es auseinander (z. B. Adjektiv als Attribut).',
  stufe=['erkennen', 'anwenden'], ab='Klasse 6, ab Lektion 7, gestaffelt nach den bis dahin eingeführten Wortklassen (ChatGPT: „ab L7“); Numeralia später ergänzen; Auffrischung Klasse 7 ab L26.',
  andockstellen=V[2]['andocken'],
  formate=['Ankreuzen: ein im Satz markiertes Wort, Wortart aus vier Angaben wählen; bei Mehrdeutigkeit zusätzlich die Wahl begründen lassen (das ist dann „anwenden“).',
           'Zuordnen: zunächst vier bis sechs eindeutige Wörter, später zwölf, auf die Spalten der Wortarten ziehen; keine automatische Lösung allein über das Feld wortart, wenn ein Wort mehrere Funktionen hat.',
           'Außenseiter: aus einer Wortreihe das Wort wählen, das nicht zur Wortart der anderen passt; nur Reihen mit genau einer Lösung, dazu die gemeinsame Wortart nennen.'],
  korrekturen_chatgpt=['Format 1: Begründung bei Mehrdeutigkeit.', 'Format 2: 4 bis 6 Wörter zunächst, zwölf später (Vorschlag: zwölf); Mehrfachfunktion nicht über wortart lösen.', 'Format 3: genau eine Lösung, gemeinsame Wortart nennen.', 'Wortart von Satzglied trennen.', 'Numeralia später ergänzen.'],
  offen=[]))
A.append(dict(nr=7, kuerzel='WB', bezeichnung='Wortbildung: Wörter in Bestandteile zerlegen und unbekannte Wörter erschließen',
  kennung=['ZZ-B1-L10-WB-1', 'ZZ-B2-L37-WB-2'],
  kann='Das Kind kann zusammengesetzte und abgeleitete lateinische Wörter in Präfix, Stamm, Ableitungssuffix und Flexionsendung zerlegen (nicht jeder Baustein kommt in jedem Wort vor), die Bedeutung eines unbekannten Wortes daraus erschließen und zu bekannten Wörtern selbst Ableitungen und Komposita bilden.',
  stufe=['erkennen', 'bilden', 'anwenden'],
  ab='Klasse 6, ab Lektion 10 mit einfachen Wortfamilien (ChatGPT: ab L10); Präfixe bei esse (ab-esse) schon in L5 nur vorbereitend; systematisch ab L37; Transfer ab L51.',
  andockstellen=V[7]['andocken'],
  formate=['Zuordnen: Präfixe mit einem Beispiel ihrer Wirkung zuordnen; keine starre Einzelbedeutung (ChatGPT: gut).',
           'Im Kontext: ein Kompositum im Satz erschließen und die Bausteine markieren; Bedeutungswandel beachten (ersetzt das reine Ankreuzen des Vorschlags).',
           'Tabelle Grundwort + Baustein = Wort mit Lücke aus Auswahl prüft nur Erkennen; für „bilden“ stellt das Kind aus einem bekannten Wort selbst ein Wort her. Assimilation und Stammwechsel erst mit Hilfen; auch Ableitungen, nicht nur Komposita.'],
  korrekturen_chatgpt=['Start ab L10 bestätigt; Vorbereitung bei esse (L5), Systematik L37, Transfer L51.', 'Präfix, Stamm, Ableitungssuffix und Flexionsendung unterscheiden.', 'Format 2 und 3 geändert (siehe Formate).', 'Ableitungen statt nur Komposita.'],
  offen=['Für den Transfer ab L51 ist keine eigene Kennung vergeben (ChatGPT nennt L51, der Vorschlag nur ZZ-B1-L10-WB-1 und ZZ-B2-L37-WB-2); die Regeln von „S.134“ (Band 3) liegen im Bestand nicht im Wortlaut vor.']))
A.append(dict(nr=6, kuerzel='RW', teil='a (Wendungen aus dem Wortschatz)', bezeichnung='Wendungen aus dem Wortschatz übersetzen und im Satz anwenden',
  kennung=['ZZ-B1-L15-RW-1'],
  kann='Das Kind kann eine gelernte lateinische Wendung (Wortschatz, z. B. honōre afficere) wörtlich und sinngemäß übersetzen, mit dem passenden Kasus im Kurzsatz verwenden und ihre übertragene Bedeutung nennen.',
  stufe=['uebersetzen', 'anwenden'],
  ab='Begrenzt auf die gelernten Wortgruppen: ab dem jeweiligen Wortschatzeintrag, spätestens ab L8 (honōre afficere), L15 als Bündelung (ChatGPT). Die Kennung ZZ-B1-L15-RW-1 des Vorschlags bleibt (L15 = Bündelung).',
  andockstellen=V[6]['andocken'],
  formate=['Zuordnen: lateinische Wendung ↔ deutsche Bedeutung (ChatGPT: gut).',
           'Ankreuzen: wörtliche Übersetzung und übertragene Bedeutung aus je drei Angaben, nur bei echtem Unterschied zwischen beiden.',
           'Im Kurzsatz (ersetzt die deutsche Sprichwortlücke, die gestrichen ist): lateinische Wendung in einem Kurzsatz ergänzen und natürlich übersetzen; den Kasus mitlernen; gleichwertige deutsche Lösungen zulassen.'],
  korrekturen_chatgpt=['Auf gelernte Wortgruppen begrenzen.', 'Format 3: deutsche Sprichwortlücke streichen, lateinische Wendung im Kurzsatz.', 'Keine englische Entsprechung verlangen (Vorschlag „deutsche oder englische Entsprechung“ entfällt).'],
  offen=['ChatGPT beginnt schon ab dem jeweiligen Wortschatzeintrag (ab L8), der Vorschlag erst ab L15; Startlektion klären.']))
A.append(dict(nr=9, kuerzel='IN', teil='Zahlzeichen (eigener Schlüssel, ohne Inschriften und Abkürzungen)', bezeichnung='Römische Zahlzeichen lesen, schreiben und anwenden',
  kennung=['ZZ-B1-L19-IN-1'],
  kann='Das Kind kann römische Zahlzeichen lesen und schreiben, sie dem Zahlwert und dem bekannten lateinischen Zahlwort zuordnen und die passende Zahl im Kontext (z. B. Sitzplatz) auswählen.',
  stufe=['erkennen', 'bilden', 'anwenden'],
  ab='Klasse 6, ab Lektion 19; zunächst nur I bis XII (die Formen von G-B1-L19-G2F zeigen die Zahlen 1 bis 12), später ein erweiterter Vorrat (Band 2, G-B2-L29-G2F). Keine unbegrenzte Generierung.',
  andockstellen=['G-B1-L19-G2F, Z-B1-L19-G2F-1 bis -3', 'G-B2-L29-G2F, Z-B2-L29-G2F-1 bis -3 (erweiterter Vorrat)', 'Übungen U-B1-L19-07, U-B1-Z119-07, U-B2-L29-07, U-B2-Z26-30-09'],
  formate=['Umwandlung in beide Richtungen: arabische Zahl ↔ römisches Zahlzeichen, erzeugt und ausgewertet (ChatGPT: gut; zunächst I bis XII).',
           'Im Kontext (ersetzt die Stifterfrage zur Inschrift): aus einem Satz oder einer Sitzplatzangabe die richtige Zahl wählen.',
           'Zuordnen (ersetzt die Abkürzungen): Zahlzeichen ↔ Zahlwert ↔ bekanntes Zahlwort.'],
  korrekturen_chatgpt=['Ziel nur für Zahlzeichen, eigener Schlüssel; Inschriften und Abkürzungen getrennt (siehe „später“).', 'Schreibkonvention nennen: IIII auf historischen Vorlagen ist nicht pauschal falsch.', 'Stufe erweitert um „bilden“.'],
  offen=['In der Vorschlagsdatei teilten sich Zahlzeichen, Inschriften und Abkürzungen einen Sammelschlüssel „IN“; hier getrennt: IN-1 Zahlzeichen (aufgenommen), IN-2 Inschrift und IN-3 Abkürzungen (später).']))
S = []  # spaeter
S.append(dict(nr=8, kuerzel='AB', bezeichnung='Aussprache und Betonung', kennung=['ZZ-B1-L04-AB-1 (nur Vorschlag)'], urteil_chatgpt='Ein eigenes Aussprache-Modul ist später vertretbar; korrektes Vorlesen und Betonung ab Anfang in den vorhandenen Zielen (z. B. Z-B1-L04-G2F-3) mitführen.', quelle=G))
S.append(dict(nr=9, kuerzel='IN', teil='Inschriften und Abkürzungen', bezeichnung='Inschriften lesen, Abkürzungen auflösen', kennung=['ZZ-B1-L15-IN-2 (Inschrift)', 'ZZ-B2-L50-IN-3 (Abkürzungen)'], urteil_chatgpt='Inschriften, Kürzel und Sentenzen später; nicht im Schlüssel der Zahlzeichen führen.', quelle=G))
S.append(dict(nr=6, kuerzel='RW', teil='b (Sentenzen)', bezeichnung='Sentenzen wörtlich und übertragen erklären', kennung=['ZZ-B2-L50-RW-2 (nur falls aufgenommen)'], urteil_chatgpt='Sentenzen später (zusammen mit Inschriften und Kürzeln); eigener Schlüssel getrennt von den Wendungen aus dem Wortschatz.', quelle=G))
N = []  # nicht aufgenommen
N.append(dict(nr=4, kuerzel='DUM', bezeichnung='dum mit Konjunktiv', urteil_chatgpt='Kein eigenes Frühziel; bei Vorkommen kontextabhängig erklären.', quelle=G))
N.append(dict(nr=5, kuerzel='RB', bezeichnung='Relativsatz ohne Bezugswort', urteil_chatgpt='Kein doppeltes Ziel neben dem bestehenden Ziel zu G-B3-L68-G1S (freier Relativsatz, L68).', quelle=G))
N.append(dict(nr=3, kuerzel='SR', bezeichnung='Sinnrichtungen bei Adverb, Präposition, Konjunktion', unklar=True,
  urteil_chatgpt='ChatGPT: „SR Nr. 3 fehlt in deiner Entscheidung“; als Querverweis ab L15 führen, keine neue Parallelreihe zu den 12 bestehenden Sinnrichtungs-Zielen.',
  hinweis='Der Vorschlag empfahl „aufnehmen (nur enger Zuschnitt)“ (ZZ-B1-L15-SR-1); in der Liste der fünf aufgenommenen Ziele fehlt SR. Hier vorläufig unter „nicht aufgenommen“ geführt, die Entscheidung liegt beim Projektleiter.', quelle=G))
AG = []  # Aufbau-Gespraech
AG.append(dict(nr=10, kuerzel='KU', bezeichnung='Sachwissen und kultureller Kontext', kennung=['ZZ-B<Band>-L<LL>-KU-1 (nur Vorschlag)'], urteil_chatgpt='Im Aufbaugespräch hoch priorisieren, schon im ersten Pilot mit bekanntem Text, Beleg und Transfer.', quelle=G, offen=['Neue Ziel-Art nötig (Entscheidung Projektleiter).']))
AG.append(dict(nr=11, kuerzel='TV', bezeichnung='Textverständnis und Textarbeit am Lesetext', kennung=['ZZ-B<Band>-L<LL>-TV-1 (nur Vorschlag)'], urteil_chatgpt='Im Aufbaugespräch hoch priorisieren, schon im ersten Pilot mit bekanntem Text, Beleg und Transfer.', quelle=G, offen=['Lateinischer Wortlaut der Lesetexte: Projektdokument „EE1 Wortlaute zum Durchlesen“ (hier nicht lesbar).']))
HINW = [
 'Entscheidung SR (Nr. 3) fehlt: ChatGPT weist darauf hin, dass die Sinnrichtungen (SR) in der Entscheidung des Projektleiters nicht vorkommen; der Vorschlag hatte „aufnehmen (nur enger Zuschnitt)“. Ich habe nicht entschieden; SR steht vorläufig unter „nicht aufgenommen“. ChatGPTs Vorschlag: Querverweis ab L15, keine neue Parallelreihe.',
 'Startlektion Wendungen (RW-a): ChatGPT will die Wendungen schon ab dem jeweiligen Wortschatzeintrag, spätestens L8, mit L15 als Bündelung; der Vorschlag nannte L15 als Beginn. Nicht entschieden, Kennung ZZ-B1-L15-RW-1 unverändert.',
 'Zahlzeichen (IN) und Wendungen (RW) waren in der Vorschlagsdatei Sammelziele; ChatGPT verlangt eigene Schlüssel. Umgesetzt: IN-1 (Zahlzeichen) und RW-1 (Wendungen) stehen als aufgenommene Ziele, IN-2/IN-3 und RW-2 unter „später“.',
 'Format-Änderungen von ChatGPT (FW-3, WA-2, WB-2/3, RW-3, IN-2/3) ersetzen Formate des Vorschlags; das ist eine Redaktionsänderung am Vorschlag, kein Widerspruch zu einer Entscheidung. Weder ChatGPT noch ich haben Aufgaben gebaut oder gegen Schülerantworten erprobt.',
 'Der Wortlaut der Entscheidung des Projektleiters (welche Ziele aufgenommen, später, nicht aufgenommen) liegt mir nicht als Datei vor; die Einteilung folgt dem Auftrag (fünf aufgenommene Ziele; Kultur und Textverständnis ins Aufbaugespräch).']
FAKTEN = ['LehrplanPLUS Latein (L2, Jgst 6) verlangt Bedeutungserschließung über lateinische Ursprungswörter (ChatGPT 1798, Quelle https://www.lehrplanplus.bayern.de/serviceinformation/l111044); Zuordnen allein belegt das noch nicht.',
          'Der ISB-Test L1 ist keine Häufigkeitsstatistik für L2.',
          'Annahme (ChatGPT): Band ≈ Jahrgang; Freigabe nach tatsächlich gelerntem Wort und Grammatikstand.',
          'Nicht nachgeprüft (ChatGPT): Brückenetymologien, Übungszählungen und lokale Prüfungsanteile für 6 bis 8.']
out = dict(meta=dict(stand='13.12.2026', status='Fassung 9; nicht in lernziele.json eingefügt (Summen 768 / 205 / 496 / 67 bleiben). Grundlage feinarbeit11_vorschlaege/zusatzziele.json mit den Korrekturen des Zweitprüfers ChatGPT (1798).', quelle_chatgpt='ergebnisse/gpt/1798.txt', hinweise_fuer_projektleiter=HINW, fakten_chatgpt=FAKTEN),
           aufgenommen=A, aufbau_gespraech=AG, spaeter=S, nicht_aufgenommen=N)
json.dump(out, open(B + 'zusatzziele.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
L = ['# Zusatzziele Fassung 9 (13.12.2026)', '',
 'Fünf Zusatzziele sind aufgenommen, aber **nicht in lernziele.json eingefügt** (Summen bleiben 768 Einträge: 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele). Grundlage: feinarbeit11_vorschlaege/zusatzziele.json/.md, korrigiert nach dem Zweitprüfer ChatGPT (1798). Maschinenlesbar: zusatzziele.json. Aufgaben sind weder gebaut noch an Schülerantworten erprobt.', '',
 '## Hinweise für den Projektleiter (ChatGPT weicht ab oder die Entscheidung fehlt)', '']
L += ['- ' + h for h in HINW]
L += ['', '## Fakten und Annahmen aus 1798', ''] + ['- ' + f for f in FAKTEN]
L += ['', '## 1. Aufgenommene Ziele', '', '| Nr | Kürzel | Kennung | Stufe | ab |', '|---|---|---|---|---|']
for z in A: L.append('| %d | %s%s | %s | %s | %s |' % (z['nr'], z['kuerzel'], ' (' + z['teil'] + ')' if 'teil' in z else '', '; '.join(z['kennung']), ', '.join(z['stufe']), z['ab'].split(';')[0].split('(')[0].strip()))
for z in A:
    L += ['', '### %s: %s' % (z['kuerzel'] + (' ' + z['teil'] if 'teil' in z else ''), z['bezeichnung']), '',
          '- **Kennung:** ' + '; '.join(z['kennung']), '- **Das Kind kann:** ' + z['kann'], '- **Stufe:** ' + ', '.join(z['stufe']), '- **Ab wann:** ' + z['ab'],
          '- **Andockstellen:**'] + ['  - ' + a for a in z['andockstellen']] + ['- **Aufgabenformate (nach ChatGPT 1798):**'] + ['  %d. %s' % (n, f) for n, f in enumerate(z['formate'], 1)] + ['- **Korrekturen durch ChatGPT:**'] + ['  - ' + k for k in z['korrekturen_chatgpt']]
    if z['offen']: L += ['- **Offen:**'] + ['  - ' + o for o in z['offen']]
L += ['', '## 2. Ins Aufbau-Gespräch', '']
for z in AG: L.append('- **%s (Nr. %d, %s):** %s %s%s' % (z['bezeichnung'], z['nr'], z['kuerzel'], z['urteil_chatgpt'], '(' + z['quelle'] + ') ', ' '.join(z['offen'])))
L += ['', '## 3. Später', '']
for z in S: L.append('- **%s%s (Nr. %d, %s):** %s (%s)' % (z['bezeichnung'], '', z['nr'], z['kuerzel'], z['urteil_chatgpt'], z['quelle']))
L += ['', '## 4. Nicht aufgenommen', '']
for z in N: L.append('- **%s (Nr. %d, %s):** %s%s (%s)' % (z['bezeichnung'], z['nr'], z['kuerzel'], z['urteil_chatgpt'], ' **Unklar:** ' + z['hinweis'] if z.get('unklar') else '', z['quelle']))
open(B + 'zusatzziele.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('ok', len(A), len(AG), len(S), len(N))
