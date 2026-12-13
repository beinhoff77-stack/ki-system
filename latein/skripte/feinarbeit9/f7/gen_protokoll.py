# -*- coding: utf-8 -*-
import json,re,collections,hashlib
B='/home/claude/latein/bestand/'
R=json.load(open('/home/claude/skripte/feinarbeit9/f7/pruefung.json'))
RP=json.load(open('/home/claude/skripte/feinarbeit9/f7/regel_protokoll.json'))
EP=json.load(open('/home/claude/skripte/feinarbeit9/f7/englisch_protokoll.json'))
import sys; sys.path.insert(0,'/home/claude/skripte/feinarbeit9/f7')
import texte_f7 as T
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def ja(b): return 'bestanden' if b else 'NICHT bestanden'
o=[]
a=o.append
a('# Feinarbeit 9 – Protokoll Fassung 7 (13.12.2026)\n')
a('Auftrag: Fassung 6 (bestand/alt_v6/) + Vorschläge der Feinarbeit 9 (bestand/feinarbeit9_vorschlaege/) + Korrekturen des Zweitprüfers ChatGPT (ergebnisse/gpt/1757-1777) = Fassung 7. Alles per Skript (python3 -I) in /home/claude/skripte/feinarbeit9/f7/: `bau_regel.py` (+ `texte_f7.py` = alle redaktionellen Eingriffe, `mass.py` = Abstandsmaß), `bau_englisch.py`, `bau_lemmata.py`, `pruefen_f7.py`, `gen_protokoll.py`; Rohergebnisse als `pruefung.json`, `regel_protokoll.json`, `englisch_protokoll.json` ebenda. Nicht committet.\n')
a('## 0. Sicherung und Dateien\n')
a('- Fassung 6 unverändert gesichert in `bestand/alt_v6/` (lernziele.json, lemmata.json, woerter.json; SHA-256 beginnt mit %s, %s, %s).'%(sha(B+'alt_v6/lernziele.json'),sha(B+'alt_v6/lemmata.json'),sha(B+'alt_v6/woerter.json')))
a('- `plan/englisch_v2.json` bleibt unverändert (SHA-256 beginnt mit %s); neu: `plan/englisch_v3.json`.'%sha('/home/claude/latein/plan/englisch_v2.json'))
a('- Fassung 7: `bestand/lernziele.json`, `bestand/lemmata.json`, `bestand/woerter.json` (gleiches JSON-Format wie Fassung 6: indent 1, ohne ASCII-Escapes), `plan/englisch_v3.json`.\n')
a('Konfliktregeln für ChatGPT-Urteile: 1766 geht bei Widerspruch vor 1757/1758/1764; 1768 ersetzt die Liste in 1764; 1775 geht vor 1761, 1776 vor 1762; 1771-1774 gehen vor 1760 (spätere, je Lemma gegen das Buch abgeglichene Fassung); 1770 (Positivliste) geht vor den Brückenhinweisen in 1759; 1769 vor 1759. Entscheidungen des Projektleiters im Auftrag gehen allem vor (z. B. 5 Homonym-Paare nicht zusammenlegen, obwohl 1761 es empfahl).\n')
# ---------- Teil A
a('## A. Regeltexte (lernziele.json, 125 Schritte Band 1/3)\n')
a('Vorgehen: Ausgangstext = `regel_neu` aus regeltexte_neu.json; dazu (1) Ersatzsätze/Streichungen aus 1766, 1758, 1768 als Teilersetzung (Skript prüft, dass die zu ersetzende Stelle genau einmal vorkommt), (2) die 20 Texte mit Abstand „nah“ (≥ 55) von mir eigenständig neu strukturiert (Formen und Fachwörter unverändert), (3) erneut gemessen mit dem Maß aus 1768 (SequenceMatcher, kleingeschriebene Leerraum-Tokens, autojunk=False, Verhältnis alt/neu × 100; Skript reproduziert alle 125 Werte aus 1768 exakt). Bisheriger Text (Fassung 6, `regel`) steht jetzt in `regel_alt` (bei diesen 125 war es nirgends belegt; B1 L13 und Band 2 unberührt, Skriptprüfung: gleich). Neue Felder je Schritt: `regel_stand` = „F7 eigen, ChatGPT geprüft“, `regel_abstand` (nah/mittel/eigenstaendig), `regel_offen` (Liste, leer wenn nichts offen). Zusätzlich (nicht verlangt): `regel_abstand_wert` (Zahl) und `regel_offen_hinweis` (Stichwort → Begründung, nur bei 14 Schritten mit offenen Punkten).\n')
a('Hinweis Darstellung: In vier Texten (G-B3-L58-G2F, L61-WHS, L63-GESCHAFFT, L67-GESCHAFFT) steht eine Liste mit Zeilenumbrüchen (`\\n`, Zeilenanfang „– “), weil ChatGPT 1758/1768 scanbare Listen verlangt; die App muss Zeilenumbrüche anzeigen (sonst Fließtext mit Gedankenstrichen).\n')
a('### Ergebnisse\n')
a('- Bearbeitet: %d Schritte (Band 1: %d, Band 3: %d).'%(R['regel_anzahl_bearbeitet'],R['regel_band']['1'],R['regel_band']['3']))
a('- Abstand nach Fassung 7: %s; Höchstwert %d. Die 20 Texte, die in 1768 „nah“ waren, liegen jetzt bei %d–%d (alle unter 55: %s).'%(R['regel_abstand_klassen_neu'],R['regel_abstand_max_neu'],min(v[1] for v in R['regel_20_nah_neu'].values()),max(v[1] for v in R['regel_20_nah_neu'].values()),ja(R['regel_20_nah_alle_unter_55'])))
a('- Längenzeichen: jedes Wortstück mit Längen-/Kürzezeichen aus dem alten Text steht im neuen (Wortstück-Ebene, Bindestriche trennen, wie im ersten Protokoll): %s, Abweichungen: %d.'%(ja(not R['regel_laengenzeichen_fehlend']),len(R['regel_laengenzeichen_fehlend'])))
a('- In den drei am-Druck-Fällen (B1 L04 G2 F, L23 G1 F, L07 G1 F) sind die lateinischen Formen (cupĕre, cupiō, capere/capiam, fīli-ī, Bezeichnung „kons. Konj. (ī)“) Zeichen für Zeichen unverändert; geändert ist nur der deutsche Erklärsatz (kurzes i laut ChatGPT 1766, passend zu cupi-t, capiam, fīli-ī), die Bezeichnung „(ī)“ steht weiter im Text und ist als am_druck_pruefen markiert.\n')
a('### regel_offen\n')
for st,l in R['regel_offen'].items():
    a('- **%s** (%d): %s'%(st,len(l),', '.join(l)))
a('\nBegründungen je Schritt stehen im Feld `regel_offen_hinweis`.\n')
a('### Alle 125 Schritte\n')
a('Abstand alt = Wert aus 1768 (Vorschlagstext), neu = Fassung 7. Eingriff: voll = Text eigenständig neu gefasst, ersetz = Teilersetzung, – = unverändert gegenüber Vorschlag.\n')
a('| Schritt | 1768 | alt | neu | Klasse | Eingriff | Quelle des Eingriffs | offen |')
a('|---|---|---|---|---|---|---|---|')
for i,v in RP.items():
    a('| %s | %s | %d | %d | %s | %s | %s | %s |'%(i,v['alt_f6'][0],v['alt_f6'][1],v['neu'],v['klasse'],{'voll':'voll','ersetz':'ersetz','keiner':'–'}[v['eingriff']],v['quelle'] or '',', '.join(v['offen'])))
# ---------- Teil B
a('\n## B. Englisch (plan/englisch_v3.json)\n')
a('Aufbau wie englisch_v2.json (meta + lemmata, Reihenfolge und alle v2-Felder unverändert), neu je Lemma: `englisch_v3` (gültiger Text), `stand`, `bruecke_en` (null, wo keine Brücke), bei Bedarf `bruecke_warnung`, `bruecke_entfernt` ({vorher, grund}), `falscher_freund`, `streitfall_f9` ({urteil_chatgpt, quelle_ls}), `hinweis_f9`, `quelle_f9`. Kopf: meta.hinweis = „Englisch ist Lernhilfe, kein Lösungsschlüssel.“, meta.stand_bedeutung, meta.zahlen_f7, meta.v2_stand/v2_status.\n')
z=R['englisch_stand']
a('- `stand`: v2 unveraendert %d, F9 Helfer %d, F9 ChatGPT %d (zusammen %d).'%(z['v2 unveraendert'],z['F9 Helfer'],z['F9 ChatGPT'],sum(z.values())))
a('- 101 Streitfälle: Entscheidung des Helfers (englisch_entscheidungen.json); bei den 17 von ChatGPT 1769 geänderten dessen Fassung (alle 101 stimmen mit 1769 überein: %s; 17 Änderungen übernommen: %s). „F9 Helfer“ = Streitfall, Helfer-Entscheidung weicht von v2 ab und wurde von ChatGPT bestätigt; „v2 unveraendert“ bei Streitfällen = Entscheidung gleich v2.'%(ja(R['englisch_101_gleich_1769']),R['englisch_17_aenderungen']==17))
a('- 212 Lemmata aus 1771-1774 (Buchabgleich): Vorschlag ChatGPT übernommen (alle abweichend von v2); eckige Zusätze aus 1771/1774 (curare „Zeile L63 trennen“, praemium, species) stehen als `hinweis_f9`, nicht im Englischtext. Die 1760-Stichprobenkorrekturen sind in diesen 212 enthalten (alle 10 ChatGPT-Fälle; beatus: laut 1760 keine Änderung). Wo 1760 und 1771-1774 abweichen, gilt 1771-1774:')
for k,t,n in EP['konflikte_1760_vs_1771']: a('  - %s: 1760 „%s“ → übernommen 1771-1774 „%s“'%(k,t,n))
a('- Brücken: nur nach Positivliste 1770 (83 Zeilen): %d Brücken übernommen (%d davon mit `bruecke_warnung`), %d mit „–“ weggelassen (alte Brücke und Grund in `bruecke_entfernt`), alle übrigen Lemmata `bruecke_en` = null. Falsche Freunde (`falscher_freund`: true) %d – die Liste (occurrere, sollicitare, convincere, rapere, alter, conficere, cogere, familiaris, infestus, ambulare, princeps, deducere, angustiae, simulacrum) ist meine Auswahl nach dem Wortlaut der Warnungen in 1770; ChatGPT hat nicht selbst markiert. Wo 1759 und 1770 abweichen (porta „portcullis“, parere „repertoire“, opus est, consuescere), gilt 1770.'%(R['englisch_zahlen']['bruecken_positivliste'],R['englisch_zahlen']['bruecken_mit_warnung'],R['englisch_zahlen']['bruecken_weggelassen'],R['englisch_zahlen']['falsche_freunde_markiert']))
a('- Lemmata ohne englische Angabe: %d (%s). IDs aus den ChatGPT-Listen nicht im Bestand: 101er-Liste %d, 212er-Liste %d, Brücken %d (alle gefunden).'%(len(R['englisch_ohne_angabe']),ja(not R['englisch_ohne_angabe']),len(R['englisch_ids_nicht_gefunden']['101']),len(R['englisch_ids_nicht_gefunden']['212']),len(R['englisch_ids_nicht_gefunden']['bruecken'])))
a('- Grenze (1760/1763/1777): Der Semikolon-Screen zeigt 289 Lemmata mit weniger englischen als deutschen Bedeutungsgruppen; ChatGPT hat davon nur die 212 + 101 einzeln abgeglichen. Englisch ist deshalb Lernhilfe, kein Lösungsschlüssel; vollständig geprüft ist die Basis nicht.\n')
# ---------- Teil C
a('## C. Lemmata und Wörter (keine Kennung geändert oder gelöscht)\n')
a('**C1 Homonyme.** Die 5 Paare ubi, post, ut, causa, quo sind nicht zusammengelegt: beide Lemmata tragen `gleiches_wort_wie` ([andere lemma_id]) und `verwendung` (kurzer Text nach 1775: ubi Ort/Zeit, post mit/ohne Akk., ut nach Modus, causa Nomen/causā nach Genitiv, quo Richtung/Zweck mit Komparativ). Die 7 anderen Paare (hic, parere, cum, ne, occidere, liber, latus): beide Lemmata tragen `homonym_getrennt_weil` (Grund aus 1775, mit Nennung des Partners; bei occidere der Hinweis, dass occīdī/occidī nur ohne Längenzeichen gleich sind). Die Liste homonym_entscheidungen in lemmata.json bleibt unverändert.\n')
a('**C2 Kernwörter.** Neu ergänzt (Feld `kernwort_lemma_ids` in woerter.json, gespiegelt in lemmata.json → nicht_lemmatisiert sowie in `wendungen`/`wendungen_zuordnung` des Kernwort-Lemmas, Zuordnungsart wie bei der Wendung; Vermerk in `zuordnung_hinweis`): W-B2-L37-24 +evenire; W-B3-L64-10 +ut-2 (fieri bleibt); W-B3-L51-11 +cupido; W-B3-L67-15 und -16 +neque-nec; W-B3-L62-05 +dare; W-B1-L10-04 +afficere; W-B2-L36-19 +ducere; W-B3-L67-26 +latus-2; W-B2-L47-19 +afficere +honor; W-B2-L38-08 +deponere; W-B3-L56-16 und -17 +velle +nolle. Bei W-B3-L56-16/-17 ist utinam nur noch Querverweis (`querverweis_lemma_ids`; bei L-utinam `querverweis_wendungen` statt `wendungen`), weil es nicht im Text steht (1775). W-B1-L12-24: modus bleibt Kern, is nur als Notiz (`notiz_lemma_ids`: L-is, `notiz`), kein Abrufziel. W-B2-L47-19: zusätzlich `am_druck_pruefen`: „Kasus Caesarī/Caesarem“ und `keine_kasusaufgabe`: true (Quellzeile unverändert).\n')
a('Die 10 Wendungen ohne Kernwort (1775: nūllō modō, ex eō tempore, rēs pūblica, negāre/auxilium, homō dē plēbe, diēs noctēsque, sub monte, terrā marīque, in summō templō, vel etiam): `kernwort_lemma_ids` standen in woerter.json schon (aus Feinarbeit 6) und stimmen mit 1775 überein; in lemmata.json fehlten sie (zuordnung „unklar“, leere Listen). Jetzt: Spiegel in nicht_lemmatisiert, Eintrag in `wendungen`/`wendungen_zuordnung` der Kernwort-Lemmata, zuordnung = „fachlich_zugeordnet“; die Einträge in `unklar` bleiben stehen mit Zusatzfeld `aufgeloest_f7`. Abweichung von 1775: bei ex eō tempore steht in woerter.json zusätzlich L-e-ex (Funktionswort, 1761: nur optional); ich habe es nicht gelöscht.\n')
a('**C3 Sammelzeile W-B3-L63-12.** Das Schema erlaubt je Buchzeile nur ein `lemma_id` (hier L-curare). Neu: Feld `weitere_lemma_ids` = [L-dare, L-suscipere, L-tradere], `gemeinsamer_hinweis` = „mit Gerundivum im Akkusativ“ und `bedeutung_je_lemma` bei der Buchzeile (Quellzeile selbst – buch_latein, buch_deutsch, lemma_id, markierung usw. – Zeichen für Zeichen unverändert). In den Lemmata: L-curare behält seine frühere Bedeutung und bekommt für L63 nur „lassen“ (bedeutungen_gesamt, auftreten; der Quelltext der Klammerzeile steht dort im Unterfeld `quellzeile`); L-dare, L-suscipere und L-tradere bekommen ein Auftreten L63 (Bedeutung geben / auf sich nehmen / übergeben, gemeinsamer_hinweis, `quellzeile`) und `wiederholt_in` an der passenden Bedeutung; `verweise_sammeleintrag` dort neu formuliert. Abgeleitete Statistik angepasst: lemmata.zahlen.auftreten_verteilung (dare 3→4, suscipere und tradere 2→3 Auftreten) und zahlen.wendungen_zuordnung (unklar 10→0, fachlich_zugeordnet 43→53).\n')
a('**C4 W-B3-L66-22**: Feld `ist_notiz_zu` = W-B3-L66-21 (woerter.json und nicht_lemmatisiert); Zeile und Kernwort L-quippe unverändert, nicht gelöscht.\n')
# ---------- Pruefungen
a('## D. Prüfungen (Skript pruefen_f7.py)\n')
s=R['summen_f7']
a('| Prüfung | Ergebnis |')
a('|---|---|')
a('| Summen unverändert (1753 Buchzeilen, 1272 Lemmata, 205 Grammatikschritte, 496 Kann-Ziele, 67 Wortschatz-Ziele; zusätzlich 302 nicht_lemmatisiert) | %s: %d / %d / %d / %d / %d |'%(ja(R['summen_ok']),s['buchzeilen'],s['lemmata'],s['grammatikschritte'],s['kann_ziele'],s['wortschatz_ziele']))
a('| Kennungsmengen identisch zu Fassung 6 (woerter, lemmata, lernziele, nicht_lemmatisiert, unklar; auch Reihenfolge) | %s |'%ja(R['kennungsmengen_ok']))
a('| Feld-Diff: außerhalb der erlaubten Felder/Einträge nichts geändert | %s (Abweichungen: %d) |'%(ja(R['feld_diff_ok']),len(R['feld_diff_verstoesse'])))
a('| Regeltexte: Längen-/Kürzezeichen-Wortstücke alt ⊂ neu | %s |'%ja(not R['regel_laengenzeichen_fehlend']))
a('| Regeltexte: regel_alt = Fassung-6-Text; B1 L13 und Band 2 unverändert; regel_stand überall gesetzt | %s |'%ja(R['regel_regel_alt_gleich_f6'] and R['regel_l13_band2_unveraendert'] and R['regel_stand_alle']))
a('| Regeltexte: 20 „nah“-Texte nach Neufassung unter 55 (Maß 1768) | %s (Höchstwert aller 125: %d) |'%(ja(R['regel_20_nah_alle_unter_55']),R['regel_abstand_max_neu']))
a('| Englisch: kein Lemma ohne englische Angabe | %s |'%ja(not R['englisch_ohne_angabe']))
a('| Englisch: alle lemma_ids der ChatGPT-Listen im Bestand gefunden (101 + 212 + 83) | %s |'%ja(not any(R['englisch_ids_nicht_gefunden'].values())))
a('| Englisch: gleiche Lemma-Reihenfolge wie v2 und lemmata.json; Brücken nur Positivliste | %s |'%ja(R['englisch_ids_gleich'] and R['englisch_bruecken_nur_positivliste']))
a('| curare-Regressionstest (1776) | %s |'%ja(R['curare_regression']['ok']))
a('| Wendungen: woerter.json = nicht_lemmatisiert = Lemma-wendungen konsistent; keine Wendung ohne Kernwort | %s |'%ja(not R['wendungen_konsistenz'] and not R['wendungen_ohne_kernwort_nach_f7']))
a('| Homonyme: 10 + 14 Lemmata mit Zusatzfeld, gleiches_wort_wie symmetrisch, alle 24 Lemmata noch vorhanden | %s |'%ja(R['homonyme']['symmetrisch'] and R['homonym_lemmata_alle_noch_getrennt'] and len(R['homonyme']['gleiches_wort_wie'])==10 and len(R['homonyme']['getrennt_weil'])==14))
a('')
a('### Feld-Diff Fassung 6 → 7 (geänderte Einträge je Datei und Feld)\n')
a('| Datei | geänderte Einträge | Felder (Anzahl Einträge) |')
a('|---|---|---|')
for k,v in R['feld_diff'].items():
    if isinstance(v,dict): a('| %s | %d | %s |'%(k,v['geaenderte_eintraege'],', '.join('%s %d'%(f,n) for f,n in sorted(v['je_feld'].items()))))
a('| lemmata.json Kopfteil | – | nur zahlen: %s |'%', '.join(R['feld_diff']['lemmata.zahlen_geaendert']))
a('| englisch_v3.json | 1272 Lemmata mit neuen Feldern; Text geändert bei %d |  englisch_v3, stand, bruecke_en (+ Zusatzfelder) |'%(R['englisch_zahlen']['stand']['F9 ChatGPT']+R['englisch_zahlen']['stand']['F9 Helfer']))
a('')
cr=R['curare_regression']
a('### curare-Regressionstest\n')
a('- Quellzeile W-B3-L63-12 (buch_latein, buch_deutsch, lemma_id, seite, pos_im_buch, markierung, formangaben) Zeichen für Zeichen unverändert: %s.'%ja(all(cr['quellzeile_unveraendert'].values())))
a('- L-curare: bedeutungen_gesamt = %s; frühere Bedeutung erhalten, L63 „lassen“; „geben“, „auf sich nehmen“, „übergeben“ stehen weder in bedeutungen_gesamt noch in buch_deutsch der Auftreten (nur im Unterfeld `quellzeile` als Quellzitat): %s. Englisch „%s“ ohne give/hand over/undertake: %s.'%(cr['curare_bedeutungen'],ja(cr['curare_keine_der_drei_als_bedeutung']),cr['curare_englisch'],ja(cr['curare_englisch_ohne_give_hand'])))
a('- L-dare / L-suscipere / L-tradere: Auftreten L63 mit eigener Bedeutung und Hinweis „mit Gerundivum im Akkusativ“: %s / %s / %s (Auftreten gesamt %d / %d / %d).'%(ja(cr['L-dare']['ok']),ja(cr['L-suscipere']['ok']),ja(cr['L-tradere']['ok']),cr['L-dare']['anzahl_auftreten'],cr['L-suscipere']['anzahl_auftreten'],cr['L-tradere']['anzahl_auftreten']))
a('')
# ---------- nicht umgesetzt
a('## E. ChatGPT-Korrekturen, die nicht (vollständig) umgesetzt wurden\n')
E=[
('1758/1764/1766','Zu lange Regelkarten teilen: B1 L24 G1 S (drei Karten Satzbau/Zeiten/Sinnrichtungen), L19 G1 F, L17 G1 S, L01 G2 F, L23 G1 F, L04 G2 F, B3 L68 G2 S, B3 L53 WHS, B1 L20 G1 S, B3 L51 G1 F','absichtlich offen (Auftrag): regel_offen „zu_lang_teilen“; Text nur dort geändert, wo 1766 Sachfehler nennt (L24 G1 S, L23 G1 F, L04 G2 F)'),
('1758/1768','B3 L52 G1 F: Sternchenwörter (māgnopere, valdē, paulum) – eigene Steigerungstabelle einbetten und die drei Adverbien ihren Grundformen zuordnen, sonst Sternchenhinweis entfernen','offen: „braucht_tabelle_oder_beispiel“; Zuordnung zu Grundformen nicht geraten'),
('1758/1768','B3 L61 WHS: Beispiele zu den Ablativfunktionen (als aufklappbare Wiederholung mit je einem Beispiel)','nur nach Kasus gegliedert; keine Beispiele erfunden; offen: „braucht_tabelle_oder_beispiel“'),
('1768','B3 L54 G3 S: Zeitfolge (Consecutio temporum) daneben anzeigen','Kontextsatz geändert; Anzeige der Tabelle ist App-Sache; offen: „braucht_tabelle_oder_beispiel“'),
('1766','B1 L04 G2 F und B1 L23 G1 F: „alle Bezeichnungen mit ī korrigieren“ (cupĕre/capere gehören zur kons. Konjugation mit kurzem i)','nicht geändert (Auftrag: Formen/Bezeichnung nicht ändern); am_druck_pruefen; Erklärsatz nennt kurzes i'),
('1766','B1 L07 G1 F: kein „zweifaches langes ī“','Formen fīli-us, fīli-ī unverändert; Erklärsatz nach 1766 gefasst; am_druck_pruefen'),
('1768','B3 L51 G1 F und die in 1768 mit „ändern“ markierten langen Karten (B1 L17 G1 S, L19 G1 F, L20 G1 S, L01 G2 F, B3 L53 WHS, B3 L68 G2 S): 1768 nennt keinen konkreten Ersatz außer dem Teilen','Text unverändert, nur Markierung zu_lang_teilen'),
('1766','Annahme: Tabellen-, Seiten- und Kastenverweise („siehe Tabelle“, S.xxx, Kasten, T3.x) entfernen, wenn Formen/Beispiele nicht direkt an der Karte mitgeliefert werden','nicht pauschal gestrichen (Formen stehen im Feld formen der Schritte); 26 Regeltexte enthalten noch solche Verweise, die App muss die Daten mitzeigen'),
('1775','B1 L22-18: Normalform nūllō modō, Quellschreibung (nūllo modō) separat','nicht umgesetzt (kein Feld dafür vorgesehen); Quellzeile unverändert'),
('1775','Rolle des Kernworts in Klammern (evenire „Prädikat“, ut-2 „Inhaltssatz“, cupido „Ablativ“, neque-nec „Negation“, dare „feste Verbindung“, latus-2 „latere, Seite“, ducere „heiraten nur als Wendung“)','nicht gespeichert (Schema kennt keine Rolle je Kernwort); Kernwort selbst ist verknüpft'),
('1775/1761','Keine automatische Freischaltung späterer Lemmata durch Rückverknüpfungen; Funktionswörter (ex, de, in) nur dann als Kernwort, wenn die App Präpositionen trainiert','App-Regel, nicht Daten; L-e-ex bei W-B1-L22-21 bleibt wie in Fassung 6'),
('1777','Bedeutungen an Konstruktion, Numerus und Einführungslektion binden; Migrationstest alter IDs und Lernstände','Datenmodell-/App-Aufgabe; keine IDs geändert'),
('1760/1763/1777','289 heuristisch markierte Englisch-Zeilen einzeln gegen ein Wörterbuch belegen','nur die 212 + 101 von ChatGPT genannten Lemmata geändert; Rest bleibt „v2 unveraendert“ (Englisch = Lernhilfe)'),
('1760','L-beatus: laut 1760 keine Änderung nötig (Helfervorschlag „happy, blessed“ nicht übernommen)','bewusst nicht geändert'),
('1757','Karten wirken pädagogisch nicht neu strukturiert („Merke“, „Geschafft“, parallele Listen)','nur Hinweis; nicht änderbar ohne Fachredaktion'),
]
for q,t,w in E: a('- **%s** – %s → %s'%(q,t,w))
a('')
a('Mit Einschränkung gelöst (bitte gegenlesen): B1 L22 G1 S und B1 L24 G2 S – Buchbeispiel samt Übersetzung aus dem Feld `buchbeispiele` des Schritts in den Regeltext eingefügt (1758: „Beleg mit Übersetzung ergänzen“); die Übersetzung stammt aus dem Bestand, nicht von mir. B1 L24 G2 S: Satz „Erst wird Amulius davon gehört haben (audīverit), dann wird er handeln (aget)“ nach 1768.\n')
a('Superseded (kein Fehler): 1759 vs. 1769/1770 (porta „portcullis“, parere „repertoire“, opus est „operate“, consuescere); 1760 vs. 1771-1774 (6 Lemmata, siehe B); 1761 (5 Paare zusammenlegen) vs. Projektleiter-Entscheidung (nicht zusammenlegen); 1762 (dare nur bei eigenem Beleg verknüpfen) vs. 1776 (dare ebenfalls verknüpfen).\n')
open(B+'feinarbeit9_protokoll.md','w').write('\n'.join(o)+'\n')
print(len(o),'Zeilen')
