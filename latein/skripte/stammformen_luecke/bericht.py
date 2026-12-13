#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/stammformen_luecke/bericht.py
# Liest stammformen_luecke.json (von schliesse.py), zaehlt Zusammenfassungen und schreibt
# stammformen_luecke.md (Hauptteil knapp, offene Liste als Anhang) und ergaenzt die JSON.
import json, re, collections
AUS = '/home/claude/latein/plan/formen_erzeugung'
d = json.load(open(AUS + '/stammformen_luecke.json', encoding='utf-8'))
v = d['verben']
E = v['einzelfaelle']
K = {e['lemma_id']: e for e in E}

geschl = [e for e in E if e['status'] == 'geschlossen']
offen = [e for e in E if e['status'] != 'geschlossen']
offen_ppp = [e for e in E if e['status'] == 'offen_PPP']
offen_beide = [e for e in E if e['status'] == 'offen_beide']
pass2 = [e for e in E if e['pass_'] == 2]

def nur_b1_perf(e):
    q = e['perfekt_quellen']
    return bool(q) and all(s.startswith(('Anhang B1', 'Kasten B1')) for s, _ in q)

ppp_nur_b1 = [e for e in offen_ppp if nur_b1_perf(e)]
offen_eigen_ppp = [e for e in offen if e['status'] and (e.get('ppp_eigen') or False)]
# Eigene Angaben im Bestand (ohne Anhang) fuer die offenen Verben
eig_ppp = {}
for x in E:
    pass
nur_inf = [e for e in E if e['klasse'] == 'TEIL_nur_infinitiv']
nur_inf_praes = [e for e in nur_inf if e['praesens_quellen']]
nur_praes = [e for e in E if e['klasse'] == 'TEIL_nur_praesensstamm']
nur_praes_perf_ppp = [e for e in nur_praes if e['status'] == 'geschlossen']
kl = collections.Counter(e['klasse'] for e in E)
kl_geschl = collections.Counter(e['klasse'] for e in geschl)
kl_offen = collections.Counter(e['klasse'] for e in offen)

# Substantive: Sichtpruefung der Fundstellen (Ergebnis einer Sichtung, mit Beleg)
SUB_BEWERTUNG = {
    'L-orator': ('geschlossen', 'Gen. Sg. ōrātōris in Tabelle band1/grammatik/band1_grammatik_L01-12_neu.json (Musterwort ōrātor, Zeile Gen. ōrātōr-is); Schritt band2/grammatik/band2_grammatik_L38-50_A.json nennt ōrātor, ōrātōris (m)'),
    'L-amor': ('nur Beispielsatz', 'amōris nur in Buchbeispiel "Venus dea amōris est" (band2/formen/band2_formen_buch_konsens.json, Feld beispiel_im_buch), keine Tabelle; Zweifel'),
    'L-liberi': ('Pluraletantum', 'līberī m (Pl.) im Bestand; Gen. Pl. nicht gefunden; kein Gen. Sg. nötig'),
    'L-vis': ('Buch-Lücke', 'Tabelle band1/formen/band1_formen_buch_konsens.json: Gen. Sg. und Dat. Sg. stehen als "–"; Gen. Pl. vīr-ium vorhanden'),
    'L-honor': ('offen, Hinweis', 'honōris nur in band1/wortschatz/band1_wortschatz_v3.json (Feld nachher, Vorstufe); in v4 und Bestand nicht; Herkunft klären'),
}
SUB_OFFEN = ['L-mercator', 'L-senator', 'L-gladiator', 'L-fur', 'L-clamor', 'L-dolor']
sub = d['substantive_ohne_genitiv']
sub_zaehl = collections.Counter()
for s in sub:
    if s['lemma_id'] in SUB_BEWERTUNG:
        s['bewertung'] = SUB_BEWERTUNG[s['lemma_id']][0]
        s['beleg'] = SUB_BEWERTUNG[s['lemma_id']][1]
    else:
        s['bewertung'] = 'offen'
        s['beleg'] = 'keine Genitivform in Tabellen, Wortschatz oder Schritten gefunden (Suche Stamm + Gen.-Endung)'
    sub_zaehl[s['bewertung']] += 1

# 49 Sonderzeichen: drei Muster
S = d['verbangaben_sonderzeichen']['einzelfaelle']
def muster3(a):
    if re.search(r'\((?!m\.|in m\.|ā|ab)', a) and re.search(r'\w\(\w|\(\w+\)\w|\(\w+\)$', a) and not re.search(r'\((m\.|in m\.|ā/ab|ab)', a):
        return 'Klammer im Formteil'
    if '\n' in a:
        return 'Zeilenumbruch in der Reihe'
    if re.search(r'\((m\.|in m\.|ā/ab|ā\b|ab\b)', a):
        return 'Rektionshinweis in Klammer'
    return 'sonstig'
S_M = collections.Counter(muster3(s['angabe']) for s in S)
for s in S:
    s['muster_3'] = muster3(s['angabe'])
S_in252 = [s for s in S if s['in_252']]
S_in252_geschl = [s for s in S_in252 if s.get('perf_ppp_aus_quelle')]
S_in252_offen = [s for s in S_in252 if not s.get('perf_ppp_aus_quelle')]

# Ausgabe-Zusammenfassung in JSON
d['zusammenfassung'] = dict(
    verben_unvollstaendig=252,
    geschlossen=len(geschl),
    geschlossen_davon_nur_ohne_laenge=len(pass2),
    offen=len(offen),
    offen_nur_PPP_fehlt=len(offen_ppp),
    offen_Perfekt_und_PPP_fehlen=len(offen_beide),
    offen_PPP_nur_Band1_Perfekt=len(ppp_nur_b1),
    klassen_gesamt=dict(kl), klassen_geschlossen=dict(kl_geschl), klassen_offen=dict(kl_offen),
    nur_infinitiv_mit_praesens_aus_quelle=len(nur_inf_praes), nur_infinitiv_gesamt=len(nur_inf),
    wortschatz_anhang_widersprueche=len(v['widerspruch_wortschatz_anhang_kasten']),
    wortschatz_anhang_widersprueche_inhaltlich=sum(1 for w in v['widerspruch_wortschatz_anhang_kasten'] if w[5] == 'verschieden'),
    wortschatz_unklar=v['wortschatzzeilen_unklar_nicht_verglichen'],
    substantive=dict(sub_zaehl),
    sonderzeichen_muster=dict(S_M),
    sonderzeichen_in252=len(S_in252), sonderzeichen_in252_geschlossen=len(S_in252_geschl),
)
d['substantive_ohne_genitiv'] = sub
d['verbangaben_sonderzeichen']['einzelfaelle'] = S
json.dump(d, open(AUS + '/stammformen_luecke.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------- Markdown
Z = d['zusammenfassung']
L = []
L.append('# Stammformen-Lücke: Abgleich mit vorhandenen Buchanhängen und Kastendaten (13.12.2026)')
L.append('')
L.append('Skripte: /home/claude/skripte/stammformen_luecke/schliesse.py und bericht.py (python3 -I, nur lesend). Ausgabe: stammformen_luecke.json. Bestand und band1-3 nicht geändert.')
L.append('')
L.append('## 1. Datenquellen (Fakt)')
L.append('- **Stammformenzeilen (Anhang):** band1/formen/band1_formen_buch_konsens.json (109 Zeilen; Felder Infinitiv, Präsens, Perfekt, **ohne PPP-Feld**), band2/formen/band2_stammformen_B.json (232; mit PPP), band3/formen/band3_stammformen_B.json (335; mit PPP). Zeilen „Unpersönliche Ausdrücke“ (23) sind eigene Einträge und nicht zugeordnet.')
L.append('- **kasten_stammform (160):** liegen nicht in den Banddateien, sondern in bestand/woerter.json (Band 1: 63, Band 2: 97). Feld buch_latein mit Nennform, Präsens, Perfekt, teils PPP; alle 160 Lemma-IDs stimmen mit der Nennform überein.')
L.append('- **Wortschatzzeilen:** lernwort-Zeilen in bestand/woerter.json mit gleicher Nennform.')
L.append('- Zuordnung: Nennform/Infinitiv; Pass 1 zeichengenau, Pass 2 ohne Längenzeichen und Akzent (nur wenn Pass 1 nichts trifft): Pass 1 trifft 118 Verben, Pass 2 trifft 1 Verb (pārēre, Lemma L-parere-1).')
L.append('')
L.append('## 2. Verben: 252 mit unvollständigen Stammformen (Fakt)')
L.append('| Klasse im Bestand | Verben | davon geschlossen | offen |')
L.append('|---|---|---|---|')
for k, lab in [('TEIL_nur_infinitiv', 'nur Infinitiv'), ('TEIL_nur_praesensstamm', 'nur Präsensstamm'), ('TEIL_perfekt_ohne_ppp', 'Perfekt ohne PPP'), ('NICHT_klasse', 'Klasse nicht ableitbar'), ('NICHT_ire_komposita', 'īre und Komposita')]:
    L.append('| %s | %d | %d | %d |' % (lab, kl[k], kl_geschl[k], kl_offen[k]))
L.append('| **Summe** | **252** | **%d** | **%d** |' % (Z['geschlossen'], Z['offen']))
L.append('')
L.append('**Geschlossen (Perfekt und PPP aus Anhang oder Kasten): %d von 252.** Offen: %d (davon %d nur PPP fehlend, %d Perfekt und PPP fehlend). Keine der %d PPP-Lücken hat ein Perfekt allein aus Band 1 (dort fehlt das PPP-Feld). Unter den 33 Geschlossenen ist 1 Fall, der nur ohne Längenzeichen trifft (Pass 2).' % (Z['geschlossen'], Z['offen'], Z['offen_nur_PPP_fehlt'], Z['offen_Perfekt_und_PPP_fehlen'], Z['offen_nur_PPP_fehlt']))
L.append('Zusatz (nicht in der 252-Zählung): Für die 30 Verben „nur Infinitiv“ liefern Anhang oder Kasten bei %d von %d einen Präsensbeleg.' % (Z['nur_infinitiv_mit_praesens_aus_quelle'], Z['nur_infinitiv_gesamt']))
L.append('')
L.append('## 3. Widersprüche und Zweifel')
L.append('- **Wortschatzzeile gegen Anhang/Kasten:** %d Abweichungen, alle nur in Länge oder Akzent (z. B. tétigī/tetigī, fīnxī/finxī, sīvī/sivi, ārsī/arsī, praecēpī/praecēpi). Inhaltliche Abweichungen: %d.' % (Z['wortschatz_anhang_widersprueche'], Z['wortschatz_anhang_widersprueche_inhaltlich']))
L.append('- Lemma-eigene Angabe gegen Anhang: 1 Fall (L-ardere, ārsī gegen arsī, Länge).')
L.append('- Innerhalb Anhang/Kasten nur Längenunterschied: 2 Verben (L-ire itum/ītum; L-sinere sivi/sīvī).')
L.append('- Wortschatzzeile nicht sauber zerlegbar (Doppelpunkt, z. B. prōdesse „aber: …“): %d, nicht verglichen.' % Z['wortschatz_unklar'])
L.append('- 23 Anhangzeilen „Unpersönliche Ausdrücke“ mit gleichem Infinitiv (z. B. interesse, ēvenīre, ferre) wurden bewusst nicht dem persönlichen Verb zugeordnet; sonst entstünden falsche Widersprüche (interfuit gegen interfuī).')
L.append('- Pass 2 (ohne Längenzeichen) trägt nur L-parere-1 (Nennform pārēre, Anhang parēre); als Zweifel markiert.')
L.append('- Ableitung: Dass Band-1-Perfekte ohne PPP stehen, ist Fakt des Buches (kein PPP-Feld), nicht Lücke des Skripts.')
L.append('')
L.append('## 4. Substantive ohne Genitiv (11)')
L.append('| Ergebnis | Anzahl | Lemmata |')
L.append('|---|---|---|')
groups = collections.defaultdict(list)
for s in sub:
    groups[s['bewertung']].append(s['nominativ'])
for b in ['geschlossen', 'nur Beispielsatz', 'Pluraletantum', 'Buch-Lücke', 'offen, Hinweis', 'offen']:
    if groups[b]:
        L.append('| %s | %d | %s |' % (b, len(groups[b]), ', '.join(groups[b])))
L.append('')
L.append('Belege zu den Sonderfällen stehen in der JSON (Feld beleg). Die Sichtung der Fundstellen ist eine Ableitung durch die arbeitsbiene, kein Befund des Skripts.')
L.append('')
L.append('## 5. Verbangaben mit Sonderzeichen (49 nach abdeckung_gesamt.py)')
L.append('- Die 49 sind eine Überschneidung, keine eigene Klasse: 24 davon gehören zu den 252, 25 zu den 205 vollständig lesbaren Verben.')
L.append('- Was „unlesbar“ meint: nicht unlesbar, sondern vom Muster her markiert. Drei typische Muster: (a) Rektionshinweis in Klammern, z. B. „(m. Akk.)“: %d; (b) Zeilenumbruch mitten in der Stammformenreihe, z. B. „indūxī,⏎inductum“: %d; (c) Klammer im Formteil, z. B. „al(i)tum“, „(haesūrus)“: %d.' % (S_M['Rektionshinweis in Klammer'], S_M['Zeilenumbruch in der Reihe'], S_M['Klammer im Formteil']))
L.append('- Von den 24 in den 252 sind %d durch Anhang oder Kasten vollständig belegt, %d bleiben offen.' % (len(S_in252_geschl), len(S_in252_offen)))
L.append('')
L.append('## 6. Anhang: offene Liste (Lemma-Kennung, Nennform, Lücke)')
L.append('Verben (%d):' % len(offen))
L.append('')
L.append('| Kennung | Nennform | Lücke |')
L.append('|---|---|---|')
for e in sorted(offen, key=lambda e: (e['status'], e['nennform'])):
    lu = 'PPP' if e['status'] == 'offen_PPP' else 'Perfekt + PPP'
    L.append('| %s | %s | %s |' % (e['lemma_id'], e['nennform'], lu))
L.append('')
L.append('Substantive ohne Genitiv, offen oder mit Hinweis: ' + ', '.join(
    s['lemma_id'] + ' (' + s['nominativ'] + ')' for s in sub if s['bewertung'] in ('offen', 'offen, Hinweis')))
L.append('')
open(AUS + '/stammformen_luecke.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('md zeilen', len(L))
print(json.dumps(Z, ensure_ascii=False)[:1500])
