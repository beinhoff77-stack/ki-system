# -*- coding: utf-8 -*-
"""Teil 2: nachweis.json (v2) und Zahlen fuer die Muster-Schulaufgabe. python3 -I schulaufgabe_v2.py"""
import json, re
D = '/home/claude/latein/plan/aufbau_vorbereitung/muster_schulaufgabe_v2/'
lem = json.load(open('/home/claude/latein/bestand/lemmata.json', encoding='utf-8'))['lemmata']
byg = {}
for l in lem: byg.setdefault(l['grundform'], []).append(l)
old = json.load(open(D + 'nachweis.json', encoding='utf-8'))
A = ["Mārcus et Quīntus cum senātōre in theātrō fābulam spectant.",
     "Subitō Quīntus in turbā fūrem videt; fūr pecūniam senātōris abdit.",
     "Quīntus clāmat: „Mārce, ego fūrem comprehendō, tū senātōrem vocā!“",
     "Mārcus senātōrem vocat, sed senātor amīcōs nōn audit, nam spectāre cupit.",
     "Mox Quīntus per turbam currit et fūrem comprehendit.",
     "Fūr nōn iam resistit et timet.",
     "Quīntus pecūniam senātōrī dat; senātor eum honōre afficit."]
B = ["Servī in theātrō fābulam agunt.", "Populus rīdet et clāmat: „Bene agitis!“", "Dominus autem servīs praemium dat.", "Servī gaudent. Nōn sōlum praemium, sed etiam lībertātem petunt."]
def toks(s): return re.findall(r"[^\s.,;:!?„“]+", s)
cnt_a = [len(toks(s)) for s in A]; cnt_b = [len(toks(s)) for s in B]
assert sum(cnt_a) == 61 and cnt_a == [9, 10, 9, 11, 8, 6, 8], cnt_a
# neue bzw. geaenderte Tokens: (form) -> (lemma, bestimmung)
NEU = {('amīcōs', 4): ('amīcus', 'Akk. Pl. m (o-Dekl.), Objekt zu audit'),
       ('eum', 7): ('is', 'Akk. Sg. m (Pronomen is, ea, id), bezieht sich auf Quīntus (Objekt zu afficit)'),
       ('fūr', 2): ('fūr', 'Nom. Sg. m, Subjekt des zweiten Teilsatzes'),
       ('Fūr', 6): ('fūr', 'Nom. Sg. m, Subjekt')}
altmap = {}
for e in old['wortnachweis_teil_a']: altmap.setdefault(e['form'].lower(), e)
NAMEN = {'mārcus', 'quīntus', 'mārce', 'quīntum'}
rows = []; fehler = []
for si, s in enumerate(A, 1):
    for t in toks(s):
        r = None
        if (t, si) in NEU:
            lm, b = NEU[(t, si)]
            c = byg[lm][0]; e = c['erste_einfuehrung']
            r = {'satz': si, 'form': t, 'bestimmung': b, 'lemma': lm, 'lektion': e['lektion'], 'band': e['band'], 'wort_id': e['wort_id'], 'buch': c['auftreten'][0]['buch_latein'] + ' = ' + c['auftreten'][0]['buch_deutsch'], 'status': 'bekannt'}
        else:
            o = altmap[t.lower()]
            r = dict(o); r['satz'] = si; r['form'] = t
        # Pruefung gegen lemmata.json
        if r['lemma'] == '(Eigenname)':
            if t.lower() not in NAMEN: fehler.append(('Name?', t))
        elif r['lemma'] == 'mox':
            r['status'] = 'UNBEKANNT (erste Einführung L23) -> Vokabelangabe: bald, kurz darauf'
        else:
            c = byg.get(r['lemma'])
            if not c: fehler.append(('Lemma fehlt', r['lemma'])); continue
            e = c[0]['erste_einfuehrung']
            if e['band'] != 1 or e['lektion'] > 10: fehler.append(('zu spät', r['lemma'], e))
            if r.get('lektion') != e['lektion']: fehler.append(('Lektion abweichend', r['lemma'], r.get('lektion'), e['lektion']))
        rows.append(r)
# Teil B
bold = {e['form'].lower(): e for e in old['wortnachweis_teil_b']}
rowsb = []
for t in [x for s in B for x in toks(s)]:
    o = bold.get(t.lower())
    if not o: fehler.append(('Teil B Form fehlt im alten Nachweis', t)); continue
    r = dict(o); r['form'] = t; rowsb.append(r)
    c = byg.get(r['lemma'])
    if not c: fehler.append(('B Lemma fehlt', r['lemma'])); continue
    e = c[0]['erste_einfuehrung']
    if e['band'] != 1 or e['lektion'] > 10: fehler.append(('B zu spät', r['lemma'], e))
    if r['lektion'] != e['lektion']: fehler.append(('B Lektion abweichend', r['lemma'], r['lektion'], e['lektion']))
print('Fehler:', fehler)
lemmaA = sorted({r['lemma'] for r in rows if r['lemma'] not in ('(Eigenname)',)})
je_l = {}
for lm in lemmaA:
    if lm == 'mox': continue
    l = byg[lm][0]['erste_einfuehrung']['lektion']; je_l[str(l)] = je_l.get(str(l), 0) + 1
Z = {'teil_a': {'woerter': sum(cnt_a), 'saetze': len(A), 'woerter_je_satz': cnt_a, 'laengster_satz': max(cnt_a), 'mittel_woerter_je_satz': round(sum(cnt_a) / len(A), 1),
     'vokabelangaben': 1, 'eigennamen_tokens': sum(1 for r in rows if r['lemma'] == '(Eigenname)'), 'verschiedene_lemmata': len([x for x in lemmaA if x != 'mox']),
     'hoechste_lektion': max(r['lektion'] for r in rows if r.get('lektion')), 'lemmata_je_einfuehrungslektion': dict(sorted(je_l.items(), key=lambda kv: int(kv[0])))},
     'teil_b': {'woerter': sum(cnt_b), 'saetze': 5, 'zeilen': 4, 'aufgaben': 7, 'be': 12, 'hoechste_lektion': max(r['lektion'] for r in rowsb), 'sprache_be': 4, 'text_be': 4, 'kultur_be': 4, 'latein_schreiben_aufgaben': 0, 'kurzantworten': 1},
     'pruefung': {'fehler_nachweis': fehler, 'alle_formen_lemma_lektion_bis_10': not [f for f in fehler]}}
print(json.dumps(Z, ensure_ascii=False))
# Satzanalysen
SA = [dict(satz=1, text=A[0], uebersetzung="Marcus und Quintus sehen sich mit einem Senator im Theater ein Theaterstück an.", analyse=old['satzanalysen'][0]['analyse'], stolpersteine=old['satzanalysen'][0]['stolpersteine'], lernziele=old['satzanalysen'][0]['lernziele']),
 dict(satz=2, text=A[1], uebersetzung="Plötzlich sieht Quintus in der Menge einen Dieb; der Dieb versteckt das Geld des Senators.",
      analyse={'art': 'Aussagesatz, 2 Hauptsätze (Semikolon)', 'teil_1': 'Quīntus (S) fūrem (Akk.-Obj.) videt; Adverbiale: subitō, in turbā (Abl., wo?)', 'teil_2': 'fūr (S, vorher Objekt) pecūniam (Akk.-Obj.) abdit; senātōris (Genitiv-Attribut zu pecūniam)'},
      stolpersteine=['Objekt (fūrem) wird im zweiten Teilsatz Subjekt (fūr)', 'Genitiv als Attribut (nicht „dem Senator“)', 'abdit = versteckt (kein „stiehlt“ verlangen, ChatGPT 1799)'], lernziele=['L5 Ablativ in turbā, in + Abl. (L9)', 'L7 G1 S Genitiv als Attribut', 'L3 G2 S Akkusativ als Objekt']),
 dict(satz=3, text=A[2], uebersetzung="Quintus ruft: „Marcus, ich ergreife den Dieb, du ruf den Senator!“", analyse=old['satzanalysen'][3]['analyse'], stolpersteine=old['satzanalysen'][3]['stolpersteine'] + ['Präsens als Ankündigung: „ich werde den Dieb schnappen“ zulassen (ChatGPT 1799)'], lernziele=old['satzanalysen'][3]['lernziele']),
 dict(satz=4, text=A[3], uebersetzung="Marcus ruft den Senator, aber der Senator hört seine Freunde nicht, denn er will zuschauen.",
      analyse={'art': '2 Sätze mit sed und nam (Komma)', 'teil_1': 'Mārcus (S) senātōrem (Akk.-Obj.) vocat', 'teil_2': 'sed senātor (S) amīcōs (Akk. Pl., Obj.) nōn audit', 'teil_3': 'nam (Begründung) [senātor] spectāre (Infinitiv als Objekt) cupit'},
      stolpersteine=['amīcōs = Akk. Pl. (die beiden Freunde Marcus und Quintus; Annahme ChatGPT 1800)', 'cupere + Infinitiv', 'Subjektwechsel, Subjekt von Teil 3 nicht neu genannt'], lernziele=['L3 G2 F Akkusativ (Plural)', 'L4 G2 F cupere + Inf.', 'L3 enim/nam']),
 dict(satz=5, text=A[4], uebersetzung="Bald läuft Quintus durch die Menge und ergreift den Dieb.", analyse=old['satzanalysen'][5]['analyse'], stolpersteine=old['satzanalysen'][5]['stolpersteine'], lernziele=old['satzanalysen'][5]['lernziele']),
 dict(satz=6, text=A[5], uebersetzung="Der Dieb leistet keinen Widerstand mehr und fürchtet sich.", analyse=old['satzanalysen'][6]['analyse'], stolpersteine=old['satzanalysen'][6]['stolpersteine'] + ['Negation nōn iam gilt nur für resistit (nicht für timet)'], lernziele=old['satzanalysen'][6]['lernziele']),
 dict(satz=7, text=A[6], uebersetzung="Quintus gibt dem Senator das Geld; der Senator erweist ihm (Quintus) Ehre.",
      analyse={'art': '2 Hauptsätze (Semikolon)', 'teil_1': 'Quīntus (S) pecūniam (Akk.-Obj.) senātōrī (Dativ-Obj.) dat', 'teil_2': 'senātor (S) eum (Akk.-Obj., = Quīntus) honōre (Abl. des Mittels) afficit'},
      stolpersteine=['Dativobjekt vs. Akkusativobjekt', 'honōre afficere (Wendung L8)', 'eum = Quintus (Selbstbezug ausgeschlossen)'], lernziele=['L6 G1 S Dativ als Objekt', 'L8 G1/G2 Ablativ, afficere', 'L10 is, ea, id'])]
for x in old['satzanalysen']: assert x['satz'] in range(1, 9)
# Aufgaben Teil B
TB = []
for a in old['teil_b_aufgaben']:
    a = dict(a); n = a['nr']
    if n == 1:
        a['frage'] = 'Welche zwei Aussagen stehen im Text?'
        a['wertung'] = 'max(0, richtige Kreuze − max(0, Kreuze − 2)); bei A + B einmal 1 BE (nicht mehr 0), bei A + C + B 1 BE'
    if n == '2a':
        a['aussage'] = 'Die Zuschauer reagieren laut. Unterstreiche genau das Verb, das den lauten Zuruf bezeichnet.'
        a['loesung'] = 'clāmat'; a['regel'] = "Markierung ist genau 'clāmat' (einfach unterstrichen). 'Populus clāmat' steht nicht zusammen im Text. 'rīdet et clāmat' wird von ChatGPT als sinnvoller Beleg genannt, passt aber nicht zum Auftrag „genau das Verb“ (siehe Liste Unklares)."
    if n == '2b':
        a['aussage'] = 'Die Sklaven bitten um Freiheit.'; a['regel'] = "Markierung enthält 'lībertātem' und 'petunt'; 'sed etiam' ist optional (doppelt unterstrichen, damit von a) unterscheidbar)"
    if n == 4:
        a['optionen'] = ['2. Pers. Sg. Präs. Ind.', '3. Pers. Pl. Präs. Ind.', '2. Pers. Pl. Präs. Ind.', '2. Pers. Pl. Imperativ']; a['loesung'] = '2. Pers. Pl. Präs. Ind. (Aktiv)'
    if n == 5: a['frage'] = 'Welches Wort aus dem Text ist mit „populär“ verwandt?'
    if n == '6a': a['aussage'] = 'Bei römischen Theateraufführungen kamen Schauspielermasken zum Einsatz.'; a['loesung'] = True
    if n == '6c': a['aussage'] = 'Viele Eltern in Rom bezahlten den Unterricht ihrer Kinder selbst.'; a['loesung'] = True
    if n in ('6a', '6b', '6c'): a['regel'] = 'Pro Zeile genau ein Kreuz; zwei oder kein Kreuz = 0 BE für die Zeile.'
    if n == 7:
        a['frage'] = 'Wie nennt man einen Sklaven, der freigelassen wurde? (eine Person)'
        a['akzeptiert'] = ['ein Freigelassener', 'der Freigelassene', 'Freigelassener', 'Freigelassene', 'libertus', 'lībertus', 'libertīnus', 'lībertīnus']
        a['nicht_akzeptiert'] = ['freigelassen (allein)', 'Plural (libertī, Freigelassene Sklaven) nur bei entsprechend offener Frage', 'Sklave', 'Freier', 'Bürger']
        a['regel'] = 'Vergleich ohne Groß-/Kleinschreibung, ohne Artikel und ohne Längenzeichen; alles andere Lehrkraft.'
    TB.append(a)
out = dict(old)
out['hinweis'] = 'VORSCHLAG/Muster, Fassung 2 (13.12.2026, nach ChatGPT 1799-1802). Zahlen per Skript skripte/feinarbeit11/f9/schulaufgabe_v2.py (python3 -I) aus bestand/lemmata.json berechnet. Fehlerwertung und Notenschlüssel nicht amtlich belegt.'
out['pass2_beschreibung'] = old['pass2_beschreibung'] + ' Fassung 2: Wortnachweis neu per Skript gegen lemmata.json (Wortform -> Lemma -> erste Einführung); alle Lemmata außer mox in Band 1 bis Lektion 10.'
out['zahlen'] = Z; out['text_a'] = A; out['text_b'] = B; out['wortnachweis_teil_a'] = rows; out['wortnachweis_teil_b'] = rowsb; out['satzanalysen'] = SA; out['teil_b_aufgaben'] = TB
out['vergleich_lj1'] = {'muster': old['vergleich_lj1']['muster'], 'dieser_entwurf': {'woerter': 61, 'saetze': 7, 'laengster_satz': 11, 'angaben': 1}}
out['notenschluessel'] = {'teil_a': old['notenschluessel']['teil_a'], 'teil_b': '1: 12–11; 2: 10–9; 3: 8–7; 4: 6–5; 5: 4–3; 6: 2–0 (die 6 hat drei Punktzahlen); Variante zu erwägen: Untergrenzen 11/9/7/6/3 (Note 4 ab 6 BE), vorab festlegen', 'gesamt': '(3*A + B)/4, zur nächstgelegenen ganzen Note, bei Gleichstand zur besseren (kleineren) Note'}
json.dump(out, open(D + 'nachweis.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# Wortzahl in die Aufgabenseite
p = D + 'schulaufgabe_kl6_L10.md'; s = open(p, encoding='utf-8').read()
s = s.replace('WORTZAHL_A', str(sum(cnt_a))).replace('WORTZAHL_B', str(sum(cnt_b))); open(p, 'w', encoding='utf-8').write(s)
