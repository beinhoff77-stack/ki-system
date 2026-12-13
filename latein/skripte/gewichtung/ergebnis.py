import json, collections, random, re, sys
sys.path.insert(0, '/home/claude/skripte/gewichtung')
import stufen as S
B = S.B
o = json.load(open('/home/claude/skripte/gewichtung/zwischen_lemmata.json'))
ST = {1: 'Kern', 2: 'wichtig', 3: 'Rand'}
ab = S.ab
byid = {x['lemma_id']: x for x in o}

# ---------- Ergänzungswörter (73)
erg = []
for f in ab['fehlende_kernwoerter']:
    if f['anzahl_listen'] < 2: continue
    il = f['in_listen']
    lid = 'E-DCC%03d' % f['dcc_rang']
    st, sb, gr, unabh, sond, ug = S.bewerte(lid, f['wort'].split()[0], '', il, ist_dcc_wortart=f['wortart_dcc'])
    if f['wortart_dcc'] in ('Preposition', 'Conjunction', 'Pronoun') and 'funktionswort' not in sond: sond.append('funktionswort')
    erg.append({'ergaenzung_id': lid, 'wort': f['wort'], 'wortart_dcc': f['wortart_dcc'], 'stufe': st, 'stufe_name': ST[st], 'stufe_nur_rangregel': sb, 'grund': gr,
                'dcc_rang': il['DCC-1000'], 'rlp_rang': il['RLP-500'], 'listen': {'DCC': il['DCC-1000'] is not None, 'RLP500': il['RLP-500'] is not None, 'KWS900': bool(il['KWS-900']), 'OCR_AS': bool(il['OCR-AS'])},
                'anzahl_listen': f['anzahl_listen'], 'unabhaengige_quellen': unabh, 'sonderfall': sond, 'unsicher': bool(ug or f.get('hinweis_bei_uns', '').startswith('bei uns')), 'unsicher_gruende': ug,
                'hinweis_bei_uns': f.get('hinweis_bei_uns')})
erg3 = []
for f in ab['fehlend_nur_in_anderen_listen']:
    if f['anzahl_listen'] >= 2: erg3.append({'woerter_je_liste': f['woerter_je_liste'], 'rlp_rang': f.get('rlp_rang')})

# ---------- Wendungen
wend = []
for n in S.nl:
    if n['art'] != 'wendung': continue
    ks = n.get('kernwort_lemma_ids', [])
    sts = [byid[k]['stufe'] for k in ks if k in byid]
    st = min(sts) if sts else None
    wend.append({'wort_id': n['wort_id'], 'band': n['band'], 'lektion': n['lektion'], 'buch_latein': n['buch_latein'], 'kernwort_lemma_ids': ks,
                 'stufe_vorschlag': st, 'unsicher': (len(ks) != 1) or n.get('zuordnung') == 'unklar', 'zuordnung': n.get('zuordnung')})

# ---------- Zahlen
zahlen = {}
zahlen['je_stufe'] = {ST[s]: sum(1 for x in o if x['stufe'] == s) for s in (1, 2, 3)}
zahlen['je_stufe_nur_rangregel'] = {ST[s]: sum(1 for x in o if x['stufe_nur_rangregel'] == s) for s in (1, 2, 3)}
zahlen['je_band'] = {str(b): {ST[s]: sum(1 for x in o if x['band'] == b and x['stufe'] == s) for s in (1, 2, 3)} for b in (1, 2, 3)}
zahlen['je_lektion'] = []
for b, l in sorted(set((x['band'], x['lektion']) for x in o) | {(x['band'], x['lektion']) for x in json.load(open(B + 'bestand/lektionen.json'))['lektionen']}):
    row = {'band': b, 'lektion': l}
    for s in (1, 2, 3): row[ST[s]] = sum(1 for x in o if x['band'] == b and x['lektion'] == l and x['stufe'] == s)
    row['gesamt'] = row['Kern'] + row['wichtig'] + row['Rand']
    zahlen['je_lektion'].append(row)
s1b3 = [x for x in o if x['stufe'] == 1 and x['band'] == 3]
s3b1 = [x for x in o if x['stufe'] == 3 and x['band'] == 1]
zahlen['stufe1_erst_band3'] = len(s1b3); zahlen['stufe1_erst_band2_oder_3'] = sum(1 for x in o if x['stufe'] == 1 and x['band'] >= 2)
zahlen['stufe3_schon_band1'] = len(s3b1)
zahlen['stufe1_band3_liste'] = [x['grundform'] for x in s1b3]
zahlen['stufe3_band1_liste'] = [x['grundform'] for x in s3b1]
zahlen['sonderfaelle'] = dict(collections.Counter(t.split(':')[0] for x in o for t in x['sonderfall']))
zahlen['unsicher'] = sum(x['unsicher'] for x in o)
zahlen['homonyme'] = sum(x['homonym'] for x in o)
zahlen['quellen_unabhaengig'] = dict(collections.Counter(x['unabhaengige_quellen'] for x in o))
zahlen['ergaenzungswoerter_je_stufe'] = dict(collections.Counter(ST[e['stufe']] for e in erg))
zahlen['wendungen_je_stufe'] = dict(collections.Counter(str(w['stufe_vorschlag']) for w in wend))
def rk(x): return x['dcc_rang'] if x['dcc_rang'] is not None else x['rlp_rang']
spaet = sorted([x for x in s1b3 if rk(x) is not None], key=lambda x: (rk(x), -x['lektion']))
fruehe = sorted([x for x in s3b1 if 'wortfamilie' not in x['sonderfall']], key=lambda x: (x['lektion'], x['grundform']))
aufg = [dict(richtung='sehr häufig, aber spät', lemma_id=x['lemma_id'], grundform=x['grundform'], rang=rk(x), band=x['band'], lektion=x['lektion'], stufe=x['stufe'], hinweis='; '.join(x['unsicher_gruende'])) for x in spaet[:20]]
aufg += [dict(richtung='selten, aber früh', lemma_id=x['lemma_id'], grundform=x['grundform'], rang=None, band=x['band'], lektion=x['lektion'], stufe=x['stufe'], hinweis=','.join(x['sonderfall'])) for x in fruehe[:20]]
zahlen['auffaelligste_40'] = aufg
# Stichprobe
random.seed(1212)
samp = {}
for s in (1, 2, 3):
    samp[s] = random.sample([x for x in o if x['stufe'] == s], 20)
ZWEIFEL = json.load(open('/home/claude/skripte/gewichtung/stichprobe_urteil.json', encoding='utf8')) if len(sys.argv) > 1 else {}
zahlen['stichprobe'] = [{'lemma_id': x['lemma_id'], 'grundform': x['grundform'], 'stufe': s, 'urteil': ZWEIFEL.get(x['lemma_id'], 'ok')} for s in (1, 2, 3) for x in samp[s]]

REGEL = ("Basisregel (Rang = DCC-Rang, ersatzweise RLP-500-Rang; DCC+RLP zählen als EINE Quelle 'LASLA', dazu KWS-900 und OCR-AS als zwei weitere unabhängige Quellen). "
 "Stufe 1 Kern: Rang <= 300 UND mind. eine Schulliste (KWS/OCR) bestätigt, ODER Rang <= 500 UND in KWS und OCR. "
 "Stufe 2 wichtig: Rang <= 1000, ODER in mind. einer Schulliste ohne Rang. Stufe 3 Rand: in keiner Liste. "
 "Sonderregeln (erst nach der Basisregel, jeweils gekennzeichnet; die Basisstufe bleibt im Feld stufe_nur_rangregel): "
 "(a) Signalwörter (Präposition, Konjunktion, Subjunktion, Pronomen, Funktionsverben esse/posse/velle/nolle/malle/ire/ferre/fieri) -> Stufe 1, sobald in irgendeiner Liste; ohne Listentreffer mind. Stufe 2; Partikeln mind. Stufe 2. "
 "(b) Musterwörter der Formentabellen -> mind. Stufe 2. (c) Dichterwörter mit Rang <= 300 ohne Prosa-Beleg (fātum, umbra, carmen, ferus) -> Stufe 2. "
 "(d) Kardinalzahlen 1-12/100/1000 -> mind. Stufe 2; Sachwortschatz, Eigennamen-nahe Wörter und Stammform-Kasten-Verben werden nur markiert, Stufe unverändert. "
 "Unsichere Zuordnungen (DCC-Zuordnung unsicher, Homonym, Rang nur aus RLP, Wortfamilie, Alias-Zeile) werden mit unsicher=true und Gründen markiert, die Stufe wird NICHT geraten.")
out = {'regel': REGEL, 'stand': '11.12.2026', 'status': 'VORSCHLAG, ungeprüft',
       'lemmata': [{'lemma_id': x['lemma_id'], 'grundform': x['grundform'], 'stufe': x['stufe'], 'stufe_name': x['stufe_name'], 'grund': x['grund'], 'dcc_rang': x['dcc_rang'], 'rlp_rang': x['rlp_rang'], 'listen': x['listen'],
                   'band': x['band'], 'lektion': x['lektion'], 'wortart': x['wortart'], 'stufe_nur_rangregel': x['stufe_nur_rangregel'], 'unabhaengige_quellen': x['unabhaengige_quellen'],
                   'sonderfall': x['sonderfall'], 'unsicher': x['unsicher'], 'unsicher_gruende': x['unsicher_gruende'], 'homonym': x['homonym']} for x in o],
       'ergaenzungswoerter': erg, 'ergaenzungswoerter_nur_andere_listen_2_listen': erg3, 'wendungen_vorschlag': wend, 'zahlen': zahlen}
json.dump(out, open(B + 'plan/wichtigkeit_woerter.json', 'w'), ensure_ascii=False, indent=1)

# ---------- Markdown
M = []
A = M.append
A('# Wichtigkeitsstufen für den Lateinwortschatz (Adeamus! C, Bd. 1-3)')
A('Stand 11.12.2026. Helfer-Ergebnis, VORSCHLAG, ungeprüft. Grundlage: `wortschatz_abgleich_kernlisten.json` (DCC-1000, RLP-500, KWS-900, OCR-AS) und `lemmata.json`. Skripte: `/home/claude/skripte/gewichtung/stufen.py`, `ergebnis.py`. Alle Zahlen kommen aus dem Skript.\n')
A('## 1. Regel (10 Zeilen)')
for t in ['1. Rang = DCC-Rang; fehlt er (Homonym-Lücke), ersatzweise der RLP-500-Rang (markiert). DCC und RLP zählen als EINE Quelle (LASLA); KWS-900 und OCR-AS sind zwei weitere. Maximal also 3 unabhängige Quellen.',
 '2. **Stufe 1 Kern**: Rang <= 300 und mind. eine Schulliste (KWS oder OCR) bestätigt; oder Rang <= 500 und in KWS und OCR.',
 '3. **Stufe 2 wichtig**: Rang <= 1000 (auch ohne Schulliste), oder in mind. einer Schulliste ohne Rang.',
 '4. **Stufe 3 Rand**: in keiner der vier Listen.',
 '5. Abweichung vom Vorschlag: "in allen unabhängigen Quellen" allein ergäbe auch bei Rang 501-1000 Stufe 1 (+170 Wörter, Kern wäre rund 600 = 47 %). Mit Rangdeckel 500 bleibt der Kern bei etwa einem Drittel. Hoher Rang ohne jede Schulliste (nur LASLA) reicht nicht für Stufe 1 (zwei unabhängige Quellen müssen übereinstimmen).',
 '6. (a) Signalwörter (Präp., Konj., Subj., Pronomen, esse/posse/velle/nolle/malle/ire/ferre/fieri): Stufe 1 sobald in irgendeiner Liste; sonst mind. Stufe 2. Partikeln mind. Stufe 2.',
 '7. (b) Musterwörter der Formentabellen: mind. Stufe 2. (c) Dichterwörter mit Rang <= 300: Stufe 2. (d) Kardinalzahlen mind. Stufe 2.',
 '8. Nur markiert, nicht verschoben: Sachwortschatz Römerleben, Eigennamen-nahe Wörter, Verben aus den Stammform-Kästen.',
 '9. Unsichere Zuordnung (DCC unsicher, Homonym -1/-2, Rang nur RLP, Wortfamilie, Alias-Zeile "x or y"): `unsicher=true` mit Gründen; Stufe nach Regel, nicht geraten. Die Basisstufe vor den Sonderregeln steht in `stufe_nur_rangregel`.',
 '10. Ergänzungswörter (73 fehlende Kernwörter aus >= 2 Listen) und Wendungen (Stufe = höchste Stufe der Kernwörter) nach derselben Regel bzw. als Vorschlag.']:
    A(t)
A('\n## 2. Zahlen')
z = zahlen
A('**Fakten.** Lemmata je Stufe (Basisregel -> nach Sonderregeln): ' + ', '.join('%s %d -> %d' % (ST[s], z['je_stufe_nur_rangregel'][ST[s]], z['je_stufe'][ST[s]]) for s in (1, 2, 3)) + ' (gesamt 1272).')
A('\n| Band | neu eingeführt | Stufe 1 Kern | Stufe 2 wichtig | Stufe 3 Rand | Anteil Kern |\n|---|---|---|---|---|---|')
for b in '123':
    d = z['je_band'][b]; n = sum(d.values()); A('| %s | %d | %d | %d | %d | %.0f %% |' % (b, n, d['Kern'], d['wichtig'], d['Rand'], 100 * d['Kern'] / n))
A('\n- Stufe-1-Wörter, die erst in Band 3 eingeführt werden: **%d** (in Band 2 oder 3: %d). Liste: %s.' % (z['stufe1_erst_band3'], z['stufe1_erst_band2_oder_3'], ', '.join(z['stufe1_band3_liste'])))
A('- Stufe-3-Wörter, die schon in Band 1 stehen: **%d**. Liste: %s.' % (z['stufe3_schon_band1'], ', '.join(z['stufe3_band1_liste'])))
A('- Unabhängige Quellen je Lemma (0/1/2/3): ' + ', '.join('%s: %d' % (k, z['quellen_unabhaengig'].get(k, 0)) for k in (0, 1, 2, 3)))
A('- Als unsicher markiert: %d Lemmata, davon Homonyme (-1/-2): %d. Sonderfall-Markierungen: %s.' % (z['unsicher'], z['homonyme'], ', '.join('%s %d' % kv for kv in sorted(z['sonderfaelle'].items()))))
A('- Ergänzungswörter (73): ' + ', '.join('%s %d' % kv for kv in z['ergaenzungswoerter_je_stufe'].items()) + '. Wendungen (293, Stufe-Vorschlag): ' + ', '.join('Stufe %s: %d' % kv for kv in sorted(z['wendungen_je_stufe'].items())) + ' (None = kein Kernwort zugeordnet).')
A('\n### Verteilung je Buchlektion (68 Zeilen)\n\n| Bd | L | Kern | wichtig | Rand | gesamt |\n|---|---|---|---|---|---|')
for r in z['je_lektion']: A('| %d | %d | %d | %d | %d | %d |' % (r['band'], r['lektion'], r['Kern'], r['wichtig'], r['Rand'], r['gesamt']))
A('\n### Die 40 auffälligsten Fälle\n**A. Sehr häufig, aber spät** (Stufe 1, erst Band 3; sortiert nach Rang):\n\n| Wort | Rang | Einführung | Hinweis |\n|---|---|---|---|')
for a in aufg[:20]: A('| %s | %s | B%d L%d | %s |' % (a['grundform'], a['rang'], a['band'], a['lektion'], a['hinweis']))
A('\n**B. Selten, aber früh** (Stufe 3, Band 1; die 20 frühesten, ohne Wortfamilien-Verdachtsfälle):\n\n| Wort | Einführung | Markierung |\n|---|---|---|\n' + '\n'.join('| %s | B%d L%d | %s |' % (a['grundform'], a['band'], a['lektion'], a['hinweis']) for a in aufg[20:]))
A('\nEinschätzung: Bei B ist Frühe oft sachlich begründet (Handlung in Lektion 1-9 spielt im Haus, Theater, Amphitheater). Stufe 3 heißt dort nicht "weglassen", sondern "geringere Prüfstrenge, seltene Wiederholung". Bei A sind mehrere Wörter durch Lemma-Zuordnung (Formen, Alias) verzerrt, siehe Hinweisspalte.')

def lst(filter_fn, cols=('grundform', 'stufe', 'dcc_rang'), maxn=400):
    xs = [x for x in o if filter_fn(x)]
    return xs
def fmt(x): return '%s (S%d%s, B%dL%d)' % (x['grundform'], x['stufe'], '' if x['stufe'] == x['stufe_nur_rangregel'] else ' statt S%d' % x['stufe_nur_rangregel'], x['band'], x['lektion'])
A('\n## 3. Sonderfälle (Listen)')
fw = [x for x in o if 'funktionswort' in x['sonderfall'] or 'funktionswort_partikel' in x['sonderfall']]
A('\n### (a) Funktionswörter: %d Lemmata. Frage: unabhängig vom Rang in Stufe 1?\nEntscheidung (Einschätzung): Ja für Signalwörter, die in irgendeiner Liste stehen, weil ein falsch gelesenes cum/ut/quod/quamquam den ganzen Satz kippt; hier zählt nicht die Häufigkeit, sondern die Wirkung auf das Satzverständnis. Nein für Partikeln und Adverbien (nur Mindeststufe 2). Hochgestuft durch die Regel (Stufe -> 1 bzw. 2):' % len(fw))
A(', '.join(fmt(x) for x in fw if x['stufe'] != x['stufe_nur_rangregel']) + '.')
A('Unverändert Stufe 1 bleibt der Rest (%d Wörter, u. a. et, in, ad, qui, ego, esse). Funktionswörter ohne jeden Listentreffer (nur Mindeststufe 2 durch Setzung, Fachprüfung nötig): %s.' % (sum(1 for x in fw if x['stufe'] == x['stufe_nur_rangregel']), ', '.join(x['grundform'] for x in fw if any('ohne Listentreffer' in g for g in x['unsicher_gruende']))))
mu = [x for x in o if any(t.startswith('musterwort') for t in x['sonderfall'])]
A('\n### (b) Musterwörter der Formentabellen: %d Lemmata gefunden (Quelle: Tabellentitel/Musterwort-Felder in `band1-3_formen_buch_konsens.json`, Zuordnung per Hand-Liste in `stufen.py`).\nDavon durch die Regel hochgestuft (Basis Stufe 3): %s. Weitere Musterwörter mit Stufe 2 (nicht Kern): %s. Nicht als Lemma im Bestand (Muster steckt nur in den Tabellen): %s; sie brauchen als Formenbeispiele einen eigenen Pfad (Ergänzungswort oder Formenkarte).' % (len(mu), ', '.join(x['grundform'] for x in mu if x['stufe_nur_rangregel'] == 3) or 'keines', ', '.join(x['grundform'] for x in mu if x['stufe'] == 2 and x['stufe_nur_rangregel'] == 2), ', '.join(S.MUSTER_FEHLT + ['longior', 'longissimus (Komparation)', 'duo'])))
A('Einschätzung: pulcher, ācer, brevis, dīves, vestis, ager sind nur Beispiel für ein Formenmuster; das Wort selbst bleibt Stufe 2, das Muster (Formen) sollte als eigenes Lernziel unabhängig von der Wortstufe streng geprüft werden.')
di = [x for x in o if 'dichtersprache' in x['sonderfall']]
A('\n### (c) Rang nur wegen Dichtersprache: %s\nVerfahren: Kandidaten = Rang <= 1000 ohne KWS und OCR (%d Lemmata, im Skript geprüft), davon fachlich als dichterlastig gesetzt: nur die vier Wörter mit Rang <= 300 (S1 -> S2). Übrige Verdachtsfälle mit Rang 301-1000 bleiben Stufe 2: %s.' % (', '.join(x['grundform'] + ' (Rang %s)' % x['dcc_rang'] for x in di),
   sum(1 for x in o if x['listen']['DCC'] or x['listen']['RLP500'] if not x['listen']['KWS900'] and not x['listen']['OCR_AS']),
   ', '.join(x['grundform'] for x in o if (x['dcc_rang'] or 9999) > 300 and (x['dcc_rang'] or x['rlp_rang']) and not x['listen']['KWS900'] and not x['listen']['OCR_AS'] and x['stufe'] == 2)))
A('Nicht erkennbar mit den Daten: ob Wörter wie tunc, namque (Rang entstammt der "x or y"-Zeile von tum/nam) dichtersprachlich sind; sie sind als Alias markiert.')
zw = [x for x in o if 'zahlwort' in x['sonderfall']]
sa = [x for x in o if 'sachwortschatz' in x['sonderfall']]
en = [x for x in o if 'eigenname_nah' in x['sonderfall']]
A('\n### (d) Zahlwörter, Eigennamen-nahe Wörter, Sachwortschatz\n- Zahlwörter (%d): %s. duo, quattuor ... duodecim stehen nur in der Tabelle 4 (nicht als Lemma); Vorschlag: Zahlenreihe 1-12 als ein Block Stufe 2.' % (len(zw), ', '.join(fmt(x) for x in zw)))
A('- Eigennamen-nahe (%d): %s. Römische Namen und Orte sind im Bestand sonst nicht lemmatisiert.' % (len(en), ', '.join(fmt(x) for x in en)))
A('- Sachwortschatz Römerleben/Kultur (%d markiert, von Hand gesetzte Wortliste in `stufen.py`; Stufe unverändert). Davon in Stufe 3: %s. Vorschlag: eigene Kultur-Schiene (Bildkarten, Sachwissen), nicht über die Prüfstrenge steuern.' % (len(sa), ', '.join(x['grundform'] for x in sa if x['stufe'] == 3)))
sk = [x for x in o if 'stammform_kasten' in x['sonderfall']]
A('- Verben aus den Stammform-Kästen der Lektionen (%d markiert; Stammformen sind ein eigenes Lernziel). Davon in Stufe 3: %s.' % (len(sk), ', '.join(x['grundform'] for x in sk if x['stufe'] == 3)))
wf = [x for x in o if 'wortfamilie' in x['sonderfall']]
A('\n### Wortfamilien-/Formverdacht (Stufe nicht geändert, %d Lemmata, von Hand gesetzt)\n%s.' % (len(wf), ', '.join(fmt(x) for x in wf)))

A('\n## 4. Ergänzungswörter (73 fehlende Kernwörter, Stufe nach derselben Regel)\n\n| DCC | Wort | Stufe | Listen | Sonderfall | Hinweis bei uns |\n|---|---|---|---|---|---|')
for e in sorted(erg, key=lambda e: (e['stufe'], e['dcc_rang'])): A('| %s | %s | %d | %d | %s | %s |' % (e['dcc_rang'], e['wort'], e['stufe'], e['anzahl_listen'], ','.join(e['sonderfall']), (e['hinweis_bei_uns'] or '')[:70]))
A('\nDrei weitere Wörter stehen nicht in DCC, aber in zwei anderen Listen (z. B. potius): %s.' % '; '.join('/'.join(sorted(set(e['woerter_je_liste'].values()))) for e in erg3))
A('\n## 5. Wendungen\nStufe-Vorschlag = höchste Stufe (kleinste Zahl) der zugeordneten Kernwörter. Verteilung: ' + ', '.join('Stufe %s: %d' % kv for kv in sorted(z['wendungen_je_stufe'].items())) + '. Einzelzeilen in der JSON (`wendungen_vorschlag`); unsicher bei 0 oder mehreren Kernwörtern oder Zuordnung "unklar": %d. Einschätzung: Eine Wendung aus lauter Kernwörtern kann selbst selten sein (Beispiel unten), die Ableitung ist nur ein Startwert; eine Wendung ist zusätzlich ein eigener Merkposten.' % sum(1 for w in wend if w['unsicher']))

A('\n## 6. Stichprobe (random.seed(1212), 20 je Stufe aus der Reihenfolge von lemmata.json)\nUrteil = meine fachliche Einschätzung, ob eine Lateinlehrkraft zustimmen würde (kein externer Fachmensch befragt).\n')
for s in (1, 2, 3):
    A('**Stufe %d (%s)**\n\n| Wort | Bedeutung | Rang | Listen | Bd/L | Urteil |\n|---|---|---|---|---|---|' % (s, ST[s]))
    for x in samp[s]:
        ls = ''.join(c for c, v in (('D', x['listen']['DCC']), ('R', x['listen']['RLP500']), ('K', x['listen']['KWS900']), ('O', x['listen']['OCR_AS'])) if v) or '-'
        A('| %s | %s | %s | %s | %d/%d | %s |' % (x['grundform'], x['bedeutung'].replace('\n', ' ')[:35], x['dcc_rang'] or x['rlp_rang'] or '-', ls, x['band'], x['lektion'], ZWEIFEL.get(x['lemma_id'], 'ok')))
    A('')
nz = sum(1 for t in zahlen['stichprobe'] if t['urteil'] != 'ok')
A('Ergebnis: %d von 60 mit Zweifel.' % nz)
A('\n## 7. Offene Zweifel (Einschätzung)')
A(open('/home/claude/skripte/gewichtung/zweifel.txt', encoding='utf8').read() if len(sys.argv) > 1 else '(folgt)')
open(B + 'plan/wichtigkeit_woerter.md', 'w', encoding='utf8').write('\n'.join(M) + '\n')
print(json.dumps(zahlen['je_stufe']), zahlen['je_band'], zahlen['stufe1_erst_band3'], zahlen['stufe3_schon_band1'], zahlen['ergaenzungswoerter_je_stufe'], zahlen['wendungen_je_stufe'], zahlen['sonderfaelle'], zahlen['unsicher'], nz)
