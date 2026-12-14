#!/usr/bin/env python3
# Arbeitsliste Buchpunkte (Feinarbeit 12). Nur lesend auf bestand/, plan/, band1-3.
# Ausgabe: bestand/feinarbeit12_vorschlaege/buchpunkte_gesamt.{md,json}
import json, re, sys, unicodedata, collections, os
sys.path.insert(0, '/home/claude/skripte/buchpunkte')
import verben as V

BASE = '/home/claude/latein'
OUT = f'{BASE}/bestand/feinarbeit12_vorschlaege'

def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s.lower())

LY = json.load(open(f'{BASE}/bestand/lernziele.json', encoding='utf-8'))
W = json.load(open(f'{BASE}/bestand/woerter.json', encoding='utf-8'))
LEM = {x['lemma_id']: x for x in json.load(open(f'{BASE}/bestand/lemmata.json', encoding='utf-8'))['lemmata']}
F9 = {x['kennung'] for x in json.load(open(f'{BASE}/bestand/druckpruefliste_f9.json', encoding='utf-8'))}
ANH = {}
for b in (1, 2, 3):
    ANH[b] = json.load(open(f'{BASE}/band{b}/formen/band{b}_formen_buch_konsens.json', encoding='utf-8'))
SCHRITT = {x['id']: x for x in LY if x.get('typ') == 'schritt'}
GPT_ALL = V.vgl['gpt']
WID = {w['id']: w for w in W}

items = []

def add(**kw):
    base = dict(block='', band=None, lektion=None, ort='', seite='', pages=[], kennung='', nennform='',
                frage='', bestand='', quelle='', W='B', status='offen')
    base.update(kw)
    items.append(base)

def pages_from(band, seite):
    """Seitenzahlen aus Angabe wie '181-182', '144/146/147', '181–182 / 183'."""
    s = str(seite)
    out = []
    for a, b in re.findall(r'(\d{2,3})\s*[–-]\s*(\d{2,3})', s):
        a, b = int(a), int(b)
        if a <= b and b - a < 20:
            out += list(range(a, b + 1))
    rest = re.sub(r'(\d{2,3})\s*[–-]\s*(\d{2,3})', ' ', s)
    out += [int(x) for x in re.findall(r'\b(\d{2,3})\b', rest)]
    return [(band, p) for p in sorted(set(out))]

# ---------------------------------------------------------------- 1. Stammformen-Anhang (Verben)
echte, zusatz, liste = V.build()
liste_map = {}
for x in V.einord['liste_nicht_per_regel']:
    liste_map[x['kennung']] = x
verb_rows = {}
for kid, sa, sg, diffs in echte:
    verb_rows.setdefault(kid, {'echt': True, 'diffs': diffs, 'sa': sa, 'sg': sg})
for kid, sa, sg in zusatz:
    r = verb_rows.setdefault(kid, {'echt': False, 'diffs': None, 'sa': sa, 'sg': sg})
    r['sa'], r['sg'] = sa, sg
for kid in list(verb_rows):
    if kid in V.EXCL:
        verb_rows.pop(kid)

for kid, r in sorted(verb_rows.items(), key=lambda kv: (liste_map.get(kv[0], {}).get('lektion') or '')):
    vs = V.VORS.get(kid, {})
    nf = vs.get('nennform_bestand') or LEM.get(kid, {}).get('grundform', '')
    lem = LEM.get(kid, {})
    ef = lem.get('erste_einfuehrung') or {}
    lekt_txt = liste_map.get(kid, {}).get('lektion') or (f"B{ef.get('band')} L{ef.get('lektion')}" if ef else '')
    eband = ef.get('band')
    hits = V.anhang_hits(nf)
    chosen = None
    for h in hits:
        if h[0] == eband:
            chosen = h
    if chosen is None and hits:
        chosen = hits[0]
    if chosen:
        ort = f"Anhang B{chosen[0]} S.{chosen[1]}"
        pages = [(chosen[0], chosen[1])]
        extra = [f"B{h[0]} S.{h[1]}" for h in hits if h is not chosen]
        anh = ort + (f" (auch {', '.join(extra)})" if extra else '')
        anh_status = chosen[5]
    else:
        anh = 'im Anhang Stammformen nicht gefunden'
        pages = []
        anh_status = ''
    band_for = chosen[0] if chosen else eband
    lekt_num = (re.search(r'L(\d+)', lekt_txt).group(1) if re.search(r'L(\d+)', lekt_txt or '') else ef.get('lektion'))
    r['sa'] = vs.get('sicherheit')
    r['sg'] = (GPT_ALL.get(kid) or [None] * 6)[5]
    if r['echt']:
        # Tupel aus stammformen_vergleich_kurz: (feld, Autor-Wert, Gegenprüfer-Wert)
        diff_txt = ' ; '.join(f"{d[0]}: Autor '{d[1] or '–'}' / Gegenprüfer '{d[2] or '–'}'" for d in (r['diffs'] or []))
        W_ = 'A'
        status = 'offen'
    else:
        diff_txt = 'keine Abweichung, nur Unsicherheit'
        W_ = 'B'
        status = 'offen'
    bestand = (f"{diff_txt}. Angabe Bestand: '{vs.get('angabe_bestand', '')}'. "
               f"Autor {r['sa']}, Gegenpruefer {r['sg']}. Anhang-Status: {anh_status or '-'}")
    add(block='stamm', band=band_for, lektion=int(lekt_num) if lekt_num else None,
        ort=anh, seite=(str(chosen[1]) if chosen else ''), pages=pages, kennung=kid, nennform=nf,
        frage=('Stammformen (Perfekt, PPP) im Buch nachsehen: '
               + ('Anhang-Zeile vorhanden, Form/PPP bestätigen' if chosen else 'Verb im Anhang suchen, Perfekt/PPP oder "–" abschreiben')),
        bestand=bestand,
        quelle='plan/formen_erzeugung/stammformen_vergleich_kurz.json' if r['echt'] else
               'plan/formen_erzeugung/stammformen_einordnung.json (liste_nicht_per_regel) + stammformen_vorschlag_autor.json',
        W=W_, status=status)

# ---------------------------------------------------------------- 2. Anhang Band 2/3: unsicher_A
UNS = {
    2: {1: ('B', 'Zelle Abl. Sg. n „bon-ō“ im Druck nur per Zoom bestätigt; Druckbild prüfen.'),
        2: ('B', 'Gruppenüberschrift „nē“ oder „ne“ (Makron) im Druck prüfen; Regeltext „nē … quidem“.'),
        3: ('B', 'Starkes Passiv Perf. „ich wurde gerufen …“ (Präteritum-Form) wörtlich: Druckfehler oder Buchform?'),
        5: ('B', 'Stammform 14 „iūssī“ (Längenzeichen auf u) und PPP „iussum“ im Druck prüfen.'),
        6: ('C', 'Druck „NG-Kongruenz“ (nicht KNG) bestätigen.'),
        7: ('B', 'S.264–266: Zwischenüberschriften fehlen im Druck; Gruppenzuordnung der ersten Zeilen prüfen.'),
        8: ('C', 'Nr. 95 visere: keine Gruppenüberschrift gedruckt; Zuordnung prüfen.'),
        9: ('B', 'S.267: PPP-Spalte bei unpersönlichen Ausdrücken leer gedruckt? (Akut-Teil accidere läuft).'),
        10: ('C', 'Ende des Anhangs „Stammformen“ auf S.267 bestätigen (Seitenzahl).')},
    3: {0: ('B', '„ūsque ad“: erstes Zeichen als ū (Längenstrich) oder ü? Druckbild prüfen.'),
        1: ('B', 'S.187 Kopfzeile „ne“: Längenstrich auf e (nē?) prüfen.'),
        3: ('B', 'S.189 starkes Perf. Passiv (rufen): Druck „ich wurde gerufen“ oder „bin gerufen worden“?'),
        4: ('C', 'S.197 Überschrift „enstehen“ (ohne t) im Druck bestätigen.'),
        5: ('B', 'S.198 Nr. 12 docēre, Perfekt: „docuī“ mit Längenstrich auf ī? Mauszeiger verdeckte Ende.'),
        6: ('C', 'S.199 Nr. 31 comperī/reperī: Akut gedruckt (cómperī, répperī) bestätigen.'),
        7: ('C', 'S.199 Nr. 15–21: Gruppenüberschrift fehlt im Druck; Zuordnung zu s-Perfekt prüfen.'),
        8: ('B', 'S.200 Nr. 35 cōnsuēscere: Längenzeichen in Perf./PPP im Detail prüfen.'),
        9: ('B', 'S.200 Nr. 39 conquīrere: Längenstrich auf ī im Druck prüfen (Perfekt conquīsīvī sicher).'),
        10: ('B', 'S.201 Nr. 50–64: Gruppenzuordnung; Nr. 54 intéllegō/néglegō mit Akut gedruckt bestätigen.'),
        11: ('B', 'S.202 Nr. 65–71 Gruppe; Akut-Schreibung cécidī/óccidō (cadere/occidere: Teil läuft), Zuordnung prüfen.'),
        12: ('C', 'S.203 attingere/contingere (eingerückte Zeilen am Seitenanfang): Zuordnung zu Nr. 82 prüfen.'),
        13: ('C', 'S.204 Überschrift „Kons. Konjugation (ĭ)“ (mit Breve) im Druck bestätigen; Untergruppen als Zwischenüberschriften.'),
        14: ('C', 'S.205 perficere (eingerückte Zeile am Seitenanfang): Zuordnung zu Nr. 114 prüfen.'),
        16: ('C', 'S.206 Nr. 143–146: Zwischenüberschriften fehlen im Druck; Gruppenzuordnung prüfen.')},
}
for b, d in UNS.items():
    lst = ANH[b]['unsicher_A']
    for idx, (wt, frage) in d.items():
        u = lst[idx]
        seite = u['seite'] if isinstance(u, dict) else re.findall(r'S\.(\d+)', u)[0]
        seite = str(seite)
        add(block='anhang', band=b, lektion=None, ort=f'Anhang Formentabellen B{b} S.{seite}', seite=seite,
            pages=[(b, int(seite))], kennung='-', nennform='',
            frage=frage,
            bestand=(u['text'] if isinstance(u, dict) else u)[:160],
            quelle=f'band{b}/formen/band{b}_formen_buch_konsens.json (unsicher_A)', W=wt)

# Manuelle Anhang-Punkte (Formen, Pronomen, Numeralia) ---------------------------------
add(block='anhang', band=1, lektion=3, ort='Anhang B1 S.241 (3.1 Personalpronomina); Gegenprobe B2 S.244 (3.1)',
    seite='241', pages=[(1, 241), (2, 244)], kennung='L-ego, L-tu',
    frage='Kasusformen von ego und tū (Nom., Gen., Dat., Akk., Abl., Pl.) abschreiben; Genitiv (meī, tuī, nostrī, vestrī) besonders prüfen.',
    bestand='Formen ab L10 erzeugt; Genitiv der Personalpronomen fehlt im Bestand („selten“).',
    quelle='plan/formen_erzeugung/bericht.md §3; bericht_L01-L12.md §3', W='A')
add(block='anhang', band=1, lektion=2, ort='Anhang B2 S.246 (3.5) und B3 S.179 (3.5); B1 Wortschatz L2/L3',
    seite='246 / 179', pages=[(2, 246), (3, 179)], kennung='L-quis',
    frage='Kasusformen quis/quid (Nom. bis Abl., Sg. und Pl.) aus der Interrogativ-Tabelle abschreiben.',
    bestand='nur Nennform „quis, quid“ in L1–L3 (Kasus nicht eingeführt); Erzeugung ohne Formen.',
    quelle='plan/formen_erzeugung/bericht.md §3; bericht_L01-L12.md §3', W='A')
add(block='anhang', band=1, lektion=4, ort='Anhang B1 S.243 (4.1) und Schritt G-B1-L19-G2F S.222 (Deklination)',
    seite='243 / 222', pages=[(1, 243), (1, 222)], kennung='L-tres',
    frage='Deklination von trēs (Gen. trium usw.) aus Anhang/Schritt abschreiben.',
    bestand='nur Nennform trēs bis L18; Deklination erst ab L19 (G-B1-L19-G2F).',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3', W='A')
add(block='anhang', band=1, lektion=6, ort='Anhang B1 S.247 (9.1 reguläre Verben); Wortschatz W-B1-L06-08',
    seite='247', pages=[(1, 247), (1, 156)], kennung='L-dare',
    frage='Präsensformen von dare mit Längen (dō, dās, dat, damus, datis, dant) aus dem Buch abschreiben.',
    bestand='nur dare, dō; Länge dās/damus nicht im Bestand.',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3', W='A')
add(block='anhang', band=1, lektion=8, ort='Schritt G-B1-L20-G1S S.223 (Reflexivität); Wortschatz W-B1-L08-12',
    seite='223 / 158', pages=[(1, 223), (1, 158)], kennung='L-se',
    frage='Kasusformen von sē (sibi, sē, sē …) aus der Buchtabelle oder dem Reflexiv-Abschnitt abschreiben.',
    bestand='nur Nennform sē; Formenlehre erst ab L20.',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3', W='A')
add(block='anhang', band=1, lektion=8, ort='Anhang B1 S.253 (licēre); Wortschatz W-B1-L08-18',
    seite='253 / 158', pages=[(1, 253), (1, 158)], kennung='L-licet',
    frage='Formen von licēre/licet (Präsens, Perfekt „licuit“ usw.) aus dem Anhang abschreiben.',
    bestand='nur Nennform „licet (m. Dat. und Inf.)“; Defektiv ohne Klasse.',
    quelle='plan/formen_erzeugung/bericht.md §3; stammformen_luecke.md §2', W='B')
add(block='anhang', band=1, lektion=5, ort='Wortschatz W-B1-L05-10 (fūr) und Anhang B1 S.240 (kons. Dekl.)',
    seite='154 / 240', pages=[(1, 154), (1, 240)], kennung='L-fur',
    frage='Genitiv von fūr (Form und Stamm) aus dem Buch abschreiben.',
    bestand='Genitiv/Stamm fehlt; kein -ūr-Muster ableitbar.',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3; stammformen_luecke.md §4', W='A')
add(block='anhang', band=1, lektion=5, ort='Wortschatz B1 L5 (mercātor, senātor, gladiātor, clāmor, dolor, amor) und L7 (honor)',
    seite='154 / 157', pages=[(1, 154), (1, 157)],
    kennung='L-mercator, L-senator, L-gladiator, L-clamor, L-dolor, L-amor, L-honor',
    frage='Genitiv Sg. dieser sieben Substantive im Buch abschreiben (bei amor steht nur ein Beispielsatz).',
    bestand='Genitiv fehlt; Stamm -ōr- nur aus Wortschatz-Analogie (Regel L5, ohne Beleg).',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3; stammformen_luecke.md §4', W='A')
add(block='anhang', band=1, lektion=17, ort='Anhang B1 S.240 (kons. Dekl. mit Ausnahme vīs); Wortschatz W-B1-L17-13',
    seite='240 / 169', pages=[(1, 240), (1, 169)], kennung='L-vis',
    frage='Genitiv, Dativ und Pluralformen von vīs aus dem Buch abschreiben.',
    bestand='Buch-Lücke: nur Nennform, Gen. fehlt.',
    quelle='plan/formen_erzeugung/stammformen_luecke.md §4', W='A')
add(block='anhang', band=1, lektion=10, ort='Wortschatz W-B1-L10-07',
    seite='160', pages=[(1, 160)], kennung='L-nihil',
    frage='Gibt das Buch weitere Formen zu nihil an? Wenn nein, unveränderlich lassen.',
    bestand='nur Nennform „nihil“.', quelle='plan/formen_erzeugung/bericht_L01-L12.md §3', W='B')
add(block='anhang', band=1, lektion=2, ort='Anhang B1 S.240 (Vokativ-Zeilen der Substantiv-Tabellen)',
    seite='240', pages=[(1, 240)], kennung='alle Substantive; L-deus',
    frage='Vokativ Plural der Substantive und Adjektive aus den Tabellen abschreiben; Vokativ Sg. von deus (W-B1-L04-03, S.153) prüfen.',
    bestand='Vok. Pl. nicht erzeugt; Vok. nur als Regel (L2 G1 F) und Einzelbeispiele.',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3; lernweg_L01_L02.md §8', W='A')
add(block='anhang', band=1, lektion=None, ort='Anhang B1 S.240–249 (Pronomen/Numeralia ohne Buchtabelle)',
    seite='', pages=[], kennung='L-quisnam, L-ambo, L-quisque, L-quisquis, L-quisquam',
    frage='Steht im Buch eine Formentabelle zu quisnam, ambō, quisque, quisquis, quisquam? Wenn ja, Seite nennen.',
    bestand='keine Buchtabelle gefunden (von 35 Pronomen/Numeralia 30 gefunden, 5 nicht).',
    quelle='plan/formen_erzeugung/bericht.md §4', W='B')
add(block='anhang', band=2, lektion=49, ort='Schritt G-B2-L49-G1F S.238 (Bestand: Imperativ L49); Anhang B2 Verben',
    seite='238', pages=[(2, 238)], kennung='L-dicere, L-facere (Imperativ)',
    frage='Imperativ Sg. und Pl. von dīc! und fac! aus dem Buch abschreiben; Imperativ kons. Konjugation (Längen) prüfen.',
    bestand='nicht erzeugt; Imperativ der kons. Konjugation nur aus Regeltext L4 und Anhang.',
    quelle='plan/formen_erzeugung/bericht_L01-L12.md §3, §5', W='A')

# ---------------------------------------------------------------- 3. Wortschatz: Längen/Akzent aus Anhang-Abgleich
def wlook(prefix):
    p = norm(prefix)
    for w in W:
        if norm(w.get('buch_latein', '')).startswith(p):
            return w
    return None

LAENGE = [
    (1, 15, 'W-B1-L15-31', 'L-tangere', 'tétigī (Akzent) im Wortschatz B1 L15; im Anhang B1 S.252 „tétigī“; Wortschatz B2 L38 „tetigī“ (Länge abweichend).',
     'Perfekt von tangere: Akzent (tétigī) oder Länge (tetigī)? Im Buch an beiden Stellen prüfen.', 'B', 166),
    (1, 16, 'W-B1-L16-09', 'L-fingere', 'fīnxī im Wortschatz B1 L16 und Anhang; finxī (ohne Länge) an anderer Stelle.',
     'Perfekt von fingere: fīnxī mit Längenzeichen? Stelle B2 L37 und Anhang B2 S.263 vergleichen.', 'B', 168),
    (1, 21, 'W-B1-L21-22', 'L-sinere', 'sīvī im Wortschatz B1 L21 und Anhang; sivi (ohne Länge) in B2 L36.',
     'Perfekt von sinere: sīvī oder sivi? Buch an beiden Stellen prüfen.', 'B', 173),
    (3, 62, 'W-B3-L62-02', 'L-praecipere', 'praecēpī im Wortschatz B3 L62; Anhang B3 S.204 „praecēpi“.',
     'Perfekt von praecipere: praecēpī oder praecēpi? Anhang-Zeile und Wortschatzzeile vergleichen.', 'B', 125),
    (2, 35, 'W-B2-L35-02', 'L-ire', 'Wortschatz „īre, eō, iī, ītum“ (ītum); Anhang/Kasten „itum“ (ohne Länge).',
     'PPP von īre: ītum oder itum? Anhang und Wortschatz prüfen (Längenzeichen).', 'B', 164),
    (1, 7, 'W-B1-L07-21', 'L-intellegere', 'Druckakzent „intéllegō“ im Wortschatz B1 L7; Anhang B1 S.251 ohne Akzent-Zeichen; B1 L16 „intéllegō“.',
     'Steht im Buch Akzent (intéllegō) oder Länge? Druckbild prüfen; Akzente sind keine Längenzeichen.', 'B', 157),
]
for band, lekt, wid, kid, bestand, frage, wt, seite in LAENGE:
    add(block='wort', band=band, lektion=lekt, ort=f'Wortschatz B{band} L{lekt} S.{seite}', seite=str(seite),
        pages=[(band, seite)], kennung=kid, nennform=WID.get(wid, {}).get('buch_latein', ''),
        frage=frage, bestand=bestand, quelle='plan/formen_erzeugung/stammformen_luecke.md §3; bestand/woerter.json', W=wt)

# ---------------------------------------------------------------- 4. Wortschatz: unsicher (woerter.json) + Sonderfälle
EXCL_W = {'W-B3-L63-12', 'W-B2-L46-18'}  # f9 bzw. accidere (läuft)
WGROUP = collections.OrderedDict()
for w in W:
    if not w.get('unsicher') or w['id'] in EXCL_W:
        continue
    key = (w['band'], w['lektion'], w['unsicher'])
    WGROUP.setdefault(key, []).append(w)
for (b, l, text), ws in WGROUP.items():
    s = ws[0]['seite']
    status = 'pruefen' if re.search(r'Runde|bestätigt|nachgeprüft', text) else 'offen'
    W_ = 'C' if re.search(r'Druckfehler|Form des|Anführungs|Punkt vor|Unterstreich|Anführung|span\.|Spruch', text) else 'B'
    zeilen = '; '.join(f"{x['id']} „{x.get('buch_latein', '')[:40]}“" for x in ws).replace('\n', ' / ')
    add(block='wort', band=b, lektion=l, ort=f'Wortschatz B{b} L{l} S.{s}', seite=str(s),
        pages=[(b, s)], kennung=', '.join(x['id'] for x in ws),
        nennform=f"{len(ws)} Zeile(n)",
        frage='Druckbild prüfen: ' + text[:150], bestand=f"Zeilen: {zeilen}"[:200],
        quelle='bestand/woerter.json (Feld unsicher)', W=W_, status=status)

# Wortschatz-Sonderfälle aus BERICHT §3 und korrekturen
ext = [
    ('W-B1-L25-01', 1, 25, 144, 'nūbēs, cinis, avunculus, liber (4 Einträge)',
     'Stehen nūbēs, cinis, avunculus, liber in der Wortangabe L25 (S.144/146/147) im Buch? Wenn nein, Ergänzung bestätigen.',
     'Bestand: ergaenzt_nicht_im_buch = true (Herkunft „ergänzt, steht nicht im Buch“).',
     'bestand/BERICHT.md §3 („ergaenzt_nicht_im_buch“)', 'B', ['W-B1-L25-01', 'W-B1-L25-02', 'W-B1-L25-03', 'W-B1-L25-04']),
    ('W-B1-L22-18', 1, 22, 175, 'Wendungen ohne Stichwort: nūllo modō, meī -ōrum, et … et …, ex eō tempore, dē vītā dēcēdere, in mentem venīre',
     'Zu welchem Stichwort gehört jede Wendung im Buch? Außerdem nūllō modō mit Längenzeichen (ō) prüfen.',
     'Bestand: gehoert_zu leer; „nūllo modō“ ohne Makron in v3 (1775 Normalform nūllō modō).',
     'bestand/BERICHT.md §3; korrekturen_offen.md (Feinarbeit 9, 1775)', 'B',
     ['W-B1-L22-18', 'W-B1-L22-19', 'W-B1-L22-20', 'W-B1-L22-21', 'W-B1-L22-22', 'W-B1-L22-23']),
    ('W-B1-L23-17', 1, 23, 176, 'lacrimās tenēre',
     'Unter welchem Stichwort steht „lacrimās tenēre“ im Buch (iūrāre oder Lacrima-Gruppe)?',
     'Bestand: in Quelle B unter iūrāre zugeordnet; v4 übernommen.', 'bestand/BERICHT.md §3', 'C', ['W-B1-L23-17']),
    ('W-B2-L29-26', 2, 29, 157, 'superāre (m. Abl.) / vī superāre',
     'Gehört „vī superāre“ im Buch zu superāre (Zeile 26) oder ist es eine eigene Zeile?',
     'Bestand: Zuordnung unsicher (gehoert_zu W-B1-L15-33).', 'bestand/BERICHT.md §3', 'C', ['W-B2-L29-26']),
    ('W-B3-L66-22', 3, 66, 130, 'Zusatzzeile „(im Relativsatz im Konj.)“',
     'Gehört die Zusatzzeile im Buch zur Zeile W-B3-L66-21 (quippe quī …)? Bedeutung steht im Druck wo?',
     'Bestand: buch_deutsch und stichwort leer (bewusst).', 'bestand/BERICHT.md §3 (Leere Pflichtfelder)', 'C', ['W-B3-L66-22']),
]
for wid, b, l, s, what, frage, bestand, quelle, wt, ids in ext:
    add(block='wort', band=b, lektion=l, ort=f'Wortschatz B{b} L{l} S.{s}', seite=str(s), pages=[(b, s)],
        kennung=', '.join(ids), nennform=what[:90], frage=frage, bestand=bestand, quelle=quelle, W=wt)

# Band-1 L25: Symbole und Seiten
add(block='wort', band=1, lektion=25, ort='Band 1 Lektion 25 (Einstieg/Lesetext S.144–147)', seite='144 / 146 / 147',
    pages=[(1, 144), (1, 146), (1, 147)], kennung='E-B1-L25 / W-B1-L25-*',
    frage='Seitenangaben der L25-Wortangabe (Lesetext) bestätigen; Symbole der Quelle sind römisch I, II, III statt W/G: Zuordnung prüfen.',
    bestand='Seiten laut Auftrag; Symbolfeld „unklar“; keine Grammatikschritte.',
    quelle='bestand/BERICHT.md §3; woerter.json seite', W='C')

# ---------------------------------------------------------------- 5. Grammatik: unsicher + braucht_tabelle (ohne f9)
GRAMM_EXTRA = {
    'G-B3-L53-GS-F': ('Kennung im Druck „G (S)“ und „G (F)“ in einem Schritt: als zwei Schritte oder einer? (art_des_schritts leer)', 'B'),
    'G-B1-L16-G1S': ('Zwei Sätze zum Präteritum nebeneinander im Druck (Beispiele Imperfekt/Perfekt): Wortlaut bestätigen.', 'B'),
    'G-B3-L60-G2S': ('Buch-Übersetzung von quīdam weicht von buchbeispiele ab (Druck prüfen).', 'B'),
    'G-B3-L51-G1F': ('Im Buch „dritte Deklination“ oder „konsonantisch“? Wortlaut der Überschrift prüfen.', 'C'),
    'G-B1-L12-G+S': ('Dopplung im Regeltext „Videō ea.“ (Ich sehe dies) am Druck prüfen (Feinarbeit 11: nicht geklärt).', 'C'),
    'G-B2-L41-G2S': ('Buch-Zeile „Nur streichen“ ist gedeutet: bitte im Druck gegenlesen.', 'C'),
}
PFLICHT_DRUCK_T = ('T3.4/T3.5 (Tabellenteil B3): Seite und Drucklängen der Tabellen am Original prüfen; Verweise waren '
                   'in Regeltexten, sind nun gestrichen (ChatGPT hat nicht am Original geprüft).')

ENDE = re.compile(r'Ende |Seite leer|Rest der Seite|Lektion beginnt|Seitenende|Ende Lektion')
ZUORDNUNG = re.compile(r'Zuordnung|Kennung|Überschrift|Druckfehler|Zählung|Nummerierung|Verweis|Kasten|Zeile|Randkasten|Lerntipp')
gr_ids = set()
for missing in [k for k in GRAMM_EXTRA if k not in SCHRITT]:
    print('WARN GRAMM_EXTRA nicht gefunden:', missing)
for sid, x in SCHRITT.items():
    unsicher = x.get('unsicher') or ''
    ro = x.get('regel_offen') or []
    tab = 'braucht_tabelle_oder_beispiel' in ro or 'fragment' in ro
    if not (unsicher or tab or sid in GRAMM_EXTRA):
        continue
    if sid in F9:
        continue
    gr_ids.add(sid)
    b, l, seite = x['band'], x['lektion'], str(x['seite'])
    pages = pages_from(b, seite)
    teile = []
    W_ = 'B'
    if unsicher:
        teile.append('Druckbild: ' + unsicher[:170])
        if ENDE.search(unsicher):
            W_ = 'C'
        elif ZUORDNUNG.search(unsicher) and not tab:
            W_ = 'C'
    if tab:
        hint = x.get('regel_offen_hinweis') or {}
        h = hint.get('braucht_tabelle_oder_beispiel', '') if isinstance(hint, dict) else ''
        teile.append('Buch-Tabelle/Beispiel übernehmen: ' + (h or 'Tabelle fehlt im Bestand')[:150])
        W_ = 'B'
    if sid in GRAMM_EXTRA:
        teile.append(GRAMM_EXTRA[sid][0])
        W_ = GRAMM_EXTRA[sid][1] if not tab else 'B'
    status = 'pruefen' if re.search(r'Runde|bestätigt|nachgeprüft', unsicher) else 'offen'
    add(block='gramm', band=b, lektion=l, ort=f'Schritt {sid} S.{seite}', seite=seite, pages=pages,
        kennung=sid, nennform=x.get('schritt', ''), frage=' | '.join(teile)[:420],
        bestand=(x.get('titel') or '')[:90], quelle=f"bestand/lernziele.json ({x.get('quelle_datei', '')})",
        W=W_, status=status)

# Gramm: Doppelte Kennungen (a/b) - Buch-Zuordnung der Teile
DOPP = [
    ('G-B1-L01-G3Fa / G3Fb', 1, 1, '181–182 / 183', 'Zwei Schritte mit gleicher Kennung G3 F (a: a-/e-Konj., b: esse): Seitenaufteilung im Druck bestätigen.'),
    ('G-B2-L27-G1Sa / G1Sb', 2, 27, '188 / 189', 'Zwei Schritte G1 S (Passiv / Angabe des Urhebers): Druckseiten 188/189 bestätigen.'),
    ('G-B2-L38-GESCHAFFTa / GESCHAFFTb', 2, 38, '218', 'Zwei „Geschafft!“-Kästen (ut / nē) auf S.218: Zuordnung bestätigen.'),
]
for kid, b, l, s, frage in DOPP:
    add(block='gramm', band=b, lektion=l, ort=f'Schritt {kid} S.{s}', seite=s, pages=pages_from(b, s),
        kennung=kid, frage=frage, bestand='doppelte Kennung (Suffix a/b vergeben)', quelle='bestand/BERICHT.md §3',
        W='B')

# T3.4/T3.5 Querverweise (Buch-Tabellenteil)
add(block='gramm', band=3, lektion=57, ort='Tabellenteil B3 T3.4 / T3.5 (Verweise aus Regeltexten)',
    seite='156, 167, 235 (Stellen der Verweise)', pages=[(3, 156), (3, 167), (2, 235)],
    kennung='G-B3-L60-G2F, G-B3-L66-G1F, G-B2-L47-G1F (Z-Einträge)',
    frage=PFLICHT_DRUCK_T, bestand='Verweise in Regeltexten gestrichen (kein Ersatzlink).',
    quelle='bestand/korrekturen_offen.md (Feinarbeit 11, T3.4/T3.5)', W='B')

# Vorgänger: Reihenfolge L1
add(block='gramm', band=1, lektion=1, ort='Schritte G-B1-L01-G3S (S.182) und G-B1-L01-G4F (S.183)', seite='182 / 183',
    pages=[(1, 182), (1, 183)], kennung='G-B1-L01-G3S, G-B1-L01-G4F',
    frage='Steht G 3 S „Subjekt und Prädikat“ (S.182) im Buch vor G 4 F „Nom. Pl.“ (S.183)? Die Kongruenz im Numerus braucht den Nom. Pl.',
    bestand='Lernweg: Kante G4F→G3S nicht eingetragen, Reihenfolge zu klären.',
    quelle='plan/vorgaenger/vorgaenger_L01-L12_vorschlag.md (Zeile L01-G3S)', W='B')

# Grammatik: Feinarbeit 9 „nicht geklärt“ (nur Buchfragen)

# ---------------------------------------------------------------- 6. Ausgabe
BLOCK_ORDER = {'stamm': 0, 'anhang': 1, 'wort': 2, 'gramm': 3}
BAND_NAME = {1: 'Band 1', 2: 'Band 2', 3: 'Band 3', None: 'ohne Band'}
for it in items:
    it['band'] = it['band'] if it['band'] is not None else None
items.sort(key=lambda it: (it['band'] or 9, BLOCK_ORDER[it['block']], it['lektion'] or 0, it['seite'] or ''))
for i, it in enumerate(items, 1):
    it['nr'] = i

# Zaehlungen
cnt_W = collections.Counter(it['W'] for it in items)
cnt_band = collections.Counter(it['band'] for it in items)
cnt_block = collections.Counter((it['band'], it['block']) for it in items)
pages = set()
for it in items:
    for b, p in it['pages']:
        pages.add((b, p))
pages_by_band = collections.Counter(b for b, p in pages)

json.dump({'stand': '2026-12-14', 'rolle': 'arbeitsbiene', 'anzahl': len(items),
           'je_wichtigkeit': dict(cnt_W), 'je_band': {str(k): v for k, v in cnt_band.items()},
           'seiten_distinkt': len(pages), 'seiten_je_band': {str(k): v for k, v in pages_by_band.items()},
           'punkte': items},
          open(f'{OUT}/buchpunkte_gesamt.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('items', len(items), dict(cnt_W), dict(cnt_band), 'seiten', len(pages), dict(pages_by_band))
for k, v in sorted(cnt_block.items(), key=lambda kv: -kv[1])[:12]:
    print('  block', k, v)

# ---------------------------------------------------------------- 7. Markdown
SHORT = {
    'stammformen_vergleich_kurz.json': 'stf_vergleich_kurz', 'stammformen_einordnung.json': 'stf_einordnung',
    'stammformen_vorschlag_autor.json': 'stf_vorschlag', 'bericht_L01-L12.md': 'bericht_L01-12',
    'bericht.md': 'formen/bericht', 'korrekturen_offen.md': 'korrekturen_offen', 'BERICHT.md': 'BERICHT',
    'woerter.json': 'woerter', 'lernziele.json': 'lernziele', 'stammformen_luecke.md': 'stf_luecke',
    'vorgaenger_L01-L12_vorschlag.md': 'vorgaenger', 'lernweg_L01_L02.md': 'lernweg',
}
def short_q(q):
    out = q
    for k, v in SHORT.items():
        if k in out:
            out = out.replace(k, v)
    return re.sub(r'bestand/|plan/formen_erzeugung/|plan/|bestand/feinarbeit', '', out)[:60]

def cell(s, n=None):
    s = str(s).replace('|', '/').replace('\n', ' ')
    if n and len(s) > n:
        s = s[:n - 1] + '…'
    return s

lines = []
A = lines.append
A('# Buchpunkte: Arbeitsliste für den Buchleser (Feinarbeit 12)')
A('')
A('Stand 14.12.2026 · Rolle arbeitsbiene · reine Zusammenstellung, nichts an bestand/ oder band1–3 geändert.')
A('')
A('**Nicht enthalten (läuft bei anderem Helfer):** die 24 Stellen aus `bestand/druckpruefliste_f9.md`; die Längen-/Akzentzweifel ardere, odisse, occidere-2, cadere, accidere (dazu ausgelassen: W-B2-L46-18 accidere, Stammform-Zeilen L-accidere und L-odisse).')
A('')
A('**Legende:** W = Wichtigkeit (A: ohne das kann ein Werkzeug oder Lernschritt nicht gebaut werden; B: Qualität; C: Schönheit/Druck). Status „pruefen“: der Vermerk nennt schon ein Ergebnis, ggf. streichen. Stammformen-Abweichungen: Bestand gegen Vorschlag; Sicherheit Autor/Gegenprüfer laut Datei.')
A('')
A('Hinweis Stammformen: Der Anhang Band 1 hat kein PPP-Feld (stammformen_luecke.md §1); PPP-Fragen sind nur für B2/B3 im Anhang prüfbar. Die Spalte „Autor/Gegenprüfer“ nutzt die Sicherheitsangaben aus stammformen_vorschlag_autor.json bzw. stammformen_vergleich.json (gpt).')
A('')
A('Zusatz: Bei vier der f9-Stellen fehlt außerdem eine Buch-Tabelle (G-B1-L04-G2F, G-B2-L27-G2F, G-B2-L29-G2F, G-B2-L38-G1S). Nicht hier aufgeführt; der Druckprüfer sollte die Tabellen mitnehmen.')
A('')
A('Quellen-Kürzel: stf = plan/formen_erzeugung/stammformen_*; BERICHT = bestand/BERICHT.md; korrekturen = bestand/korrekturen_offen.md; woerter/lernziele = bestand/*.json (Feld unsicher, regel_offen).')
A('')

BLK_TITLE = {'stamm': '1 Stammformen-Anhang (Verben)', 'anhang': '2 Anhang Formen/Pronomen/Tabellen', 'wort': '3 Wortschatz nach Lektion', 'gramm': '4 Grammatikseiten nach Lektion'}
for band in (1, 2, 3, None):
    bl = [it for it in items if it['band'] == band]
    if not bl:
        continue
    A(f'## {BAND_NAME[band]} ({len(bl)} Punkte)')
    A('')
    for blk in ('stamm', 'anhang', 'wort', 'gramm'):
        rows = [it for it in bl if it['block'] == blk]
        if not rows:
            continue
        A(f'### {BLK_TITLE[blk]} ({len(rows)})')
        A('')
        if blk == 'stamm':
            A('| Nr | Kennung | Nennform | Lekt. | Buch (Anhang) | Abweichung / Sicherheit | W |')
            A('|---|---|---|---|---|---|---|')
            for it in rows:
                A(f"| {it['nr']} | {it['kennung']} | {it['nennform']} | {it['lektion'] or ''} | {cell(it['ort'], 90)} | {cell(it['bestand'], 170)} | {it['W']} |")
        else:
            A('| Nr | Stelle | Frage (was nachsehen) | Kennung | Bestand/Vermerk | Quelle | W |')
            A('|---|---|---|---|---|---|---|')
            for it in rows:
                st = ' [pruefen]' if it.get('status') == 'pruefen' else ''
                A(f"| {it['nr']} | {cell(it['ort'], 70)} | {cell(it['frage'], 260)}{st} | {cell(it['kennung'], 50)} | {cell(it['bestand'], 110)} | {cell(short_q(it['quelle']), 45)} | {it['W']} |")
        A('')

A('## Zählung')
A('')
A(f"- Punkte gesamt: {len(items)}")
A(f"- nach Wichtigkeit: " + ', '.join(f"{k} {cnt_W[k]}" for k in ('A', 'B', 'C')))
A(f"- nach Band: " + ', '.join(f"{BAND_NAME[k]} {cnt_band[k]}" for k in (1, 2, 3, None) if cnt_band.get(k)))
A(f"- geschätzte Buchseiten (verschiedene Band/Seite-Paare aus den Stellen): {len(pages)} (" + ', '.join(f"Band {b}: {pages_by_band[b]}" for b in (1, 2, 3) if pages_by_band.get(b)) + ')')
A('- größte Blöcke: ' + '; '.join(f"Band {k[0]} {k[1]} {v}" for k, v in sorted(cnt_block.items(), key=lambda kv: -kv[1])[:5]))
A('')
open(f'{OUT}/buchpunkte_gesamt.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('md geschrieben')
