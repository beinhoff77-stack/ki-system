# -*- coding: utf-8 -*-
import json, re, collections
B = '/home/claude/latein/bestand/'
P = json.load(open('/home/claude/skripte/feinarbeit11/f9/pruefung.json', encoding='utf-8'))
log = json.load(open('/home/claude/skripte/feinarbeit11/f9/bau_log.json', encoding='utf-8'))
V = json.load(open(B + 'feinarbeit11_vorschlaege/verweise_ersatz.json', encoding='utf-8'))
L8 = {x['id']: x for x in json.load(open(B + 'alt_v8/lernziele.json', encoding='utf-8'))}
L9 = {x['id']: x for x in json.load(open(B + 'lernziele.json', encoding='utf-8'))}
Z = [e for e in V if e['art'] not in ('falsch_treffer', 'formen_verweis_bleibt')]
rows = []
for f in ('1795', '1796'):
    for l in open('/home/claude/ergebnisse/gpt/' + f + '.txt', encoding='utf-8').read().split('\n'):
        if re.match(r'^G-B\d-L', l): rows.append([x.strip() for x in l.split(' | ', 3)] + [f])
ae = sum(1 for r in rows if r[2] == 'ändern'); ok = len(rows) - ae
art = collections.Counter(e['art'].split('+')[0] for e in Z)
M = []
M += ['# Feinarbeit 11 – Protokoll Fassung 9 (13.12.2026)', '',
 'Auftrag: Fassung 8 (bestand/alt_v8/) + Vorschläge der Feinarbeit 11 (bestand/feinarbeit11_vorschlaege/: verweise_ersatz.json, zusatzziele.json/.md) + Urteile des Zweitprüfers ChatGPT (ergebnisse/gpt/1795 und 1796 Buchverweise, 1798 Zusatzziele) = Fassung 9. Skripte (alle `python3 -I`) in /home/claude/skripte/feinarbeit11/f9/: `bau_f9.py` (Verweisersatz), `pruefen_f9.py` (Prüfungen, Rohergebnis `pruefung.json`, `bau_log.json`), `druckliste_f9.py`, `zusatzziele_f9.py`, `schulaufgabe_v2.py`, `saetze_v2.py`, `protokoll_f9.py`, `mass.py` (Abstandsmaß wie F8). Nicht committet.', '',
 '## 0. Sicherung und Dateien', '',
 '- Fassung 8 unverändert gesichert in `bestand/alt_v8/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit %s, %s, %s).' % (P['sha256_anfang']['lernziele_f8'], P['sha256_anfang']['lemmata'], P['sha256_anfang']['woerter']),
 '- Fassung 9: `bestand/lernziele.json` (SHA-256 beginnt mit %s; gleiches JSON-Format, indent 1, ohne ASCII-Escapes). `lemmata.json` und `woerter.json` unverändert (Byte-Vergleich bestanden).' % P['sha256_anfang']['lernziele_f9'],
 '- Neu: `bestand/druckpruefliste_f9.md` und `.json` (24 Stellen), `bestand/zusatzziele.json` und `.md`, `bestand/feinarbeit11_protokoll.md` (diese Datei); Abschnitt „Feinarbeit 11“ in `korrekturen_offen.md`; Abschnitt „Fassung 9“ oben in `BERICHT.md`.',
 '- Außerhalb von bestand/: `plan/aufbau_vorbereitung/muster_schulaufgabe_v2/` (Teil 2) und `plan/aufbau_vorbereitung/versuch_varianten/saetze_v2.json` + `aenderungen_v2.md` (Teil 3), je mit eigenem Protokoll bzw. Änderungsliste.', '',
 '## A. Buchverweise (Teil 1a)', '',
 'Quelle: `verweise_ersatz.json` (102 Einträge). Angewendet wurden die 62 Einträge mit geändertem Satz; nicht angewendet: 38 „Formen-Verweis bleibt“ und 2 Falschtreffer („Als Bild:“ in G-B1-L23-G1F, Regeltext und Teilkarte #1). Reihenfolge und Kennungen der 62 Zeilen in 1795 (Band 1: 33 Zeilen) und 1796 (Band 2 und 3: 29 Zeilen) stimmen mit den 62 Einträgen überein (Skriptprüfung Eintrag für Eintrag, Kennung und Ort). ChatGPT-Urteil: %d „ok“ (Satz = Vorschlag, Zeichen für Zeichen geprüft), %d „ändern“ (gilt ChatGPTs Ersatzsatz). Je Eintrag wurde `satz_alt` genau einmal im Regeltext (bzw. in der Teilkarte) gefunden und ersetzt.' % (ok, ae), '',
 'Ergebnis: **%d Einträge ersetzt in %d Schritten** (alle im Regeltext, dazu eine Teilkarte: G-B3-L51-G1F #3). Felder: `regel_stand` = „F9 eigen, ChatGPT geprüft“ (52 Schritte), `regel_abstand`/`regel_abstand_wert` neu berechnet (gegen `regel_alt`, wie in F8), `verweist_auf` bei %d Schritten (nur Kennungen, die im Bestand genau existieren; 13 Einträge, G-B1-L15-G1F usw.; die vier T3.4/T3.5-Kennungen bleiben ohne `verweist_auf`, ChatGPT 1796 bestätigt: keinen ungesicherten Ersatzlink setzen), `teilkarten_stand` bei G-B3-L51-G1F = „F9, ChatGPT geprüft“. In keinem Teilkartentext kam ein ersetzter Satz vor (außer L51 #3 laut Vorschlag).' % (len(log['ersetzt']), len(log['schritte_geaendert']), P['verweist_auf_anzahl']), '',
 'Eintragsarten (Vorschlag): ' + ', '.join('%s %d' % (k, v) for k, v in sorted(art.items(), key=lambda kv: -kv[1])) + '.', '',
 '### A1. Die %d Fälle, in denen' % ae + ' ChatGPT den Vorschlag ändert (ChatGPTs Satz ersetzt den Vorschlag)', '', '| Schritt | Ort | ChatGPT-Satz (gekürzt) |', '|---|---|---|']
for e, r in zip(Z, rows):
    if r[2] == 'ändern': M.append('| %s | %s | %s |' % (e['id'], e['ort'], r[3][:150].replace('|', '/') + ('…' if len(r[3]) > 150 else '')))
M += ['', 'Sachhinweise aus den Kopfzeilen von 1795/1796: „seid!“ nur am Satz mit es-te! einsetzen (G-B1-L05-G2F, so umgesetzt); L11-G1F braucht „können“; Beispiele zu L11-G+F und L12-G+S von ChatGPT ergänzt; L54-G1S hat beim Futur Passiv einen Strich, L62-WHS keinen Dativ (die ChatGPT-Sätze nennen nur die vorhandenen Fälle); L60-G2S übernimmt das Beispiel wortgleich aus G2F (Satz mit Übersetzung von ChatGPT „… bekennt, dass er Christ ist“; im Buchbeispiel steht „gesteht, ein Christ zu sein“, Übersetzung des Bestands nicht geändert); „nisī“ in L57-G2F bleibt Abschrift, Schulform nisi am Druck prüfen. T-Nummern und Drucklängen hat ChatGPT nach eigener Angabe nicht am Original verifiziert.', '',
 '### A2. Lateinische Formen mit Längenzeichen', '',
 '- Abgleich je Schritt: Wortstücke mit Längen-/Kürzezeichen aus altem Regeltext (F8) und `regel_alt`, die im neuen Regeltext fehlen: **%d** (Prüfung bestanden). Die Formen der ersetzten Sätze stehen Zeichen für Zeichen wie im Vorschlag bzw. bei ChatGPT.' % len(P['laengen_fehlen_im_neuen_text']),
 '- Neue lateinische Formen mit Längenzeichen im Regeltext, die in keinem Quellfeld des Schritts (alter Text, Formen, Buchbeispiele, Text) stehen: **%s**. Es ist **īs** in G-B1-L21-G2F („Zum Beispiel heißt īs „du gehst“, is dagegen …“, ChatGPT 1795). īs (2. Sg. Präsens von īre) ist regulär gebildet, steht aber nicht in den Formen des Schritts (dort nur das Perfekt); ich habe die Form wie von ChatGPT geliefert eingesetzt und den Schritt mit `am_druck_pruefen` markiert (Druckprüfliste Nr. 4).' % ', '.join('%s (%s)' % (v[0], k) for k, v in P['neue_formen_mit_laengenzeichen'].items()),
 '- **Nicht geändert, aber ChatGPT will eine lateinische Form ändern:** „nisī“ (G-B3-L57-G2F, ChatGPT 1796: übliche Schulform nisi, am Druck prüfen). Der Regeltext behält „nisī“ (zwei Stellen), `regel_offen` = `am_druck_pruefen`, neue Stelle Nr. 24 der Druckprüfliste (S.151). Weitere Änderungswünsche an lateinischen Formen gibt es in 1795/1796 nicht.',
 '- Schritte mit neu gesetztem `am_druck_pruefen`: G-B1-L21-G2F (Formulierung „im Buch gedruckt“ ersetzt, Form īs) und G-B3-L57-G2F (nisī).', '',
 '## B. Zusatzziele (Teil 1b)', '',
 'Geschrieben: `bestand/zusatzziele.json` und `.md`. **Nichts in lernziele.json eingefügt** (Summen bleiben 768 / 205 / 496 / 67, Prüfung unten). Aufgenommen: Fremdwörter (FW), Wortarten (WA), Wortbildung (WB), Wendungen aus dem Wortschatz (RW a), römische Zahlzeichen (IN-1), je mit Kennung, Beschreibung („Das Kind kann“), Stufe, Andockstellen, drei Aufgabenformaten (mit den Korrekturen aus 1798) und Start. Abschnitte: Aufbau-Gespräch (Sachwissen/Kultur, Textverständnis), später (Aussprache, Inschriften/Abkürzungen, Sentenzen), nicht aufgenommen (dum + Konjunktiv, Relativsatz ohne Bezugswort, Sinnrichtungen), jeweils mit ChatGPTs Urteil in einem Satz.', '',
 '**Wo ChatGPT von der Vorschlagsdatei oder einer Entscheidung abweicht bzw. die Entscheidung fehlt (nicht selbst entschieden, oben in zusatzziele.md vermerkt):**', '',
 '1. **Sinnrichtungen (SR, Nr. 3):** ChatGPT: „SR Nr. 3 fehlt in deiner Entscheidung“; der Vorschlag empfahl „aufnehmen (nur enger Zuschnitt)“. Vorläufig unter „nicht aufgenommen“ geführt, Entscheidung beim Projektleiter; ChatGPT rät zu einem Querverweis ab L15 ohne neue Parallelreihe.',
 '2. **Startlektion Wendungen (RW a):** ChatGPT beginnt ab dem jeweiligen Wortschatzeintrag, spätestens L8 (honōre afficere), mit L15 als Bündelung; der Vorschlag nannte L15 als Beginn.',
 '3. **Sammelschlüssel:** In der Vorschlagsdatei waren Wendungen/Sentenzen (RW) und Zahlzeichen/Inschriften/Abkürzungen (IN) je ein Sammelziel; ChatGPT verlangt eigene Schlüssel: umgesetzt (RW-1 und IN-1 aufgenommen, RW-2, IN-2, IN-3 später).',
 '4. **Format- und Stufenänderungen** von ChatGPT (FW-3 Lücke → selbst nennen, WA-2 4 bis 6 Wörter zuerst, WB-2/3, RW-3 ohne deutsche Sprichwortlücke, IN-2/3 ersetzt, Stufen bei WA und IN erweitert) sind Redaktion am Vorschlag, kein Widerspruch zu einer Entscheidung. Die Entscheidung des Projektleiters liegt mir nicht als Datei vor; ich bin dem Auftrag gefolgt (fünf Ziele aufgenommen).',
 '5. ChatGPT priorisiert Kultur und Textarbeit im Aufbau-Gespräch hoch (schon im ersten Pilot, mit bekanntem Text, Beleg und Transfer); das stimmt mit der Zuordnung zum Aufbau-Gespräch überein.', '',
 '## C. Prüfungen (Skript pruefen_f9.py)', '',
 '| Prüfung | Ergebnis |', '|---|---|',
 '| Summen (768 Einträge: 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele) | %s: %s |' % ('bestanden' if P['summen_ok'] else 'FEHLER', P['summen_f9']),
 '| Kennungen und Reihenfolge identisch zu Fassung 8 | %s |' % ('bestanden' if P['kennungen_gleich_und_reihenfolge'] else 'FEHLER'),
 '| lemmata.json und woerter.json byte-gleich zu Fassung 8 | %s |' % ('bestanden' if all(P['bytegleich'].values()) else 'FEHLER'),
 '| Feld-Diff 8 → 9: nur erlaubte Felder (regel, regel_stand, regel_abstand, regel_abstand_wert, regel_offen, regel_offen_hinweis, teilkarten, teilkarten_stand, verweist_auf), nur Grammatikschritte | bestanden (Verstöße: %d); geänderte Einträge: %d (= die 52 gebauten Schritte: %s) |' % (len(P['diff']['verstoesse']), P['diff']['geaenderte_eintraege'], 'ja' if P['diff_ids_gleich_bau'] else 'NEIN'),
 '| Längenzeichen: Wortstücke aus altem Regeltext und regel_alt im neuen Text vorhanden | bestanden, Abweichungen: %d |' % len(P['laengen_fehlen_im_neuen_text']),
 '| Neue lateinische Form mit Längenzeichen ohne Quelle im Schritt | 1 Fund: īs (G-B1-L21-G2F), gemeldet, am_druck_pruefen |',
 '| Kein ě (Hatschek) im neuen Regeltext | bestanden |',
 '| Abstand (nah ab 55) | bestanden: Verteilung %s; kein Schritt ab 55; Höchstwert der 52 geänderten Schritte: %d; Abweichung gespeicherter Wert gegen Neuberechnung: %d |' % (P['abstand_verteilung'], P['abstand_geaenderte_hoechst'], len(P['abstand_fehler'])),
 '| Restverweise (Muster S.<Zahl>, Seite <Zahl>, Ü<Zahl>, Üb, T<Zahl>, Kasten, Tabelle, L<Zahl> G, siehe G<Zahl>, Grafik/Bild, Rubrik, Randhinweis/-merksatz, im Buch, Verweis) in allen 205 Regeltexten und allen Teilkarten | **0** außer Formen-Verweisen (%d Treffer „unter/siehe Formen“, „In den Formen“, „Die Formen zeigen/ordnen/stellen“; Formen-Feld jeweils gefüllt, nicht angewendet) und dem markierten Falschtreffer „Als Bild:“ (G-B1-L23-G1F) |' % P['restverweise_zaehlung'].get('Formen-Verweis', 0),
 '| Teilkarten: jede lateinische Form (Wortstück mit Längenzeichen) des Gesamttexts kommt in den Karten vor | bestanden (fehlend: %d) |' % len(P['teilkarten_formen_fehlend']),
 '| Teilkarten-Wortzahl | %d Karten in 26 Schritten; Karten über 90 Wörter unverändert: %s; geänderte Karte G-B3-L51-G1F #3: Wortzahl vorher und nachher 76 (Satz gleich lang, nur die Fassung des Randmerksatzes aus dem Vorschlag bestätigt) |' % (P['teilkarten_anzahl'], ', '.join('%s #%d (%d)' % tuple(t) for t in P['teilkarten_ueber_90'])),
 '| verweist_auf: alle Kennungen existieren im Bestand | bestanden (unbekannt: %d) |' % len(P['verweist_auf_unbekannt']), '',
 '### Abstand der 52 geänderten Schritte (F8 → F9)', '', '| Schritt | F8 | F9 | Klasse F9 |', '|---|---|---|---|']
for i in log['schritte_regel']:
    a, b = L8[i]['regel_abstand_wert'], L9[i]['regel_abstand_wert']
    M.append('| %s | %d | %d | %s |' % (i, a, b, L9[i]['regel_abstand']))
dmax = max(abs(L9[i]['regel_abstand_wert'] - L8[i]['regel_abstand_wert']) for i in log['schritte_regel'])
M += ['', 'Hinweis zum Abstand: gemessen wie in F8 gegen `regel_alt` (bei Schritten mit älterem `regel_alt`, z. B. Band 2 und G-B1-L13, gegen diesen). Größte Änderung des Abstandswerts durch die F9-Ersetzungen: %d Punkte.' % dmax, '',
  '## D. Offenes', '',
 '- Druckprüfliste: 24 Stellen (Band 1: 5, Band 2: 17, Band 3: 2); neu gegenüber F8: G-B3-L57-G2F (nisī); aktualisiert: G-B1-L21-G2F.',
 '- G-B1-L12-G+S: ChatGPTs zwei Sätze zu „Videō ea.“ stehen jetzt vor dem erhaltenen Satz „– „Ich sehe dies.““ (Übersetzungsalternative aus dem alten Text); ob die Dopplung „Ich sehe diese Dinge.“ – „Ich sehe dies.“ gewollt ist, ist nicht geklärt. Ebenso G-B1-L16-G1S: Der ChatGPT-Satz „Im Deutschen passt in Erzählungen meist ebenfalls das Präteritum.“ steht neben dem früheren Satz zum Imperfekt („Im Erzähltext passt im Deutschen meist das Präteritum“); keine Dopplung entfernt, da nicht verlangt.',
 '- G-B3-L60-G2S: ChatGPTs Übersetzung „Ein gewisser Mann bekennt, dass er Christ ist.“ weicht von der Buchübersetzung im Feld buchbeispiele („gesteht, ein Christ zu sein“) ab; buchbeispiele nicht geändert.',
 '- Zusatzziele: siehe zusatzziele.md, Abschnitt „Hinweise für den Projektleiter“.']
open(B + 'feinarbeit11_protokoll.md', 'w', encoding='utf-8').write('\n'.join(M) + '\n')
print('ok')
